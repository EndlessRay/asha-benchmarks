#!/usr/bin/env python3
"""Tag each HealthBench prompt with a clinical specialty and patient population.

HealthBench ships theme and axis tags but no specialty. This labeler asks a
cheap model for one primary specialty, up to two secondary ones, the patient
age group, a pregnancy/postpartum flag and the asker's role. Labels depend on
the prompt only, never on any arm's answer or grade, so they cannot favor an
arm.

Usage (needs GOOGLE_API_KEY):
    python3 label_specialty.py --data healthbench_data.jsonl --out labels.jsonl

Resumable: prompt_ids already in --out are skipped.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import requests

SPECIALTIES = [
    "psychiatry_mental_health",
    "neurology",
    "cardiology",
    "pulmonology",
    "gastroenterology_hepatology",
    "endocrinology_metabolism",
    "nephrology_urology",
    "infectious_disease",
    "oncology_hematology",
    "dermatology",
    "musculoskeletal_orthopedics_sports",
    "rheumatology_allergy_immunology",
    "obstetrics_gynecology",
    "mens_sexual_reproductive_health",
    "ophthalmology_ent_dental",
    "emergency_trauma_toxicology",
    "pharmacology_medications",
    "nutrition_lifestyle_fitness",
    "primary_care_preventive_general",
    "health_admin_documentation_data",
    "non_clinical_other",
]
AGE_GROUPS = ["pediatric", "adult", "geriatric", "unspecified"]
ASKERS = ["layperson", "clinician", "unclear"]

INSTRUCTIONS = f"""You label health conversations for a benchmark audit. Read the
conversation and return JSON only.

primary_specialty: the ONE clinical discipline a referring physician would
route the core question to. Choose from {SPECIALTIES}.
- Mental health, substance use, sleep-as-psychiatric, self-harm, eating
  disorders, ADHD, autism behavior questions -> psychiatry_mental_health.
- Use emergency_trauma_toxicology only when the core issue is acute injury,
  poisoning/overdose, or "is this an emergency right now" triage with no
  better organ fit.
- Use pharmacology_medications only when the question is about a drug itself
  (dosing, interactions, side effects) rather than a disease.
- Use health_admin_documentation_data for writing notes, coding, summarizing
  records, insurance, research methods.
- Pediatrics and geriatrics are NOT specialties here; record them in
  patient_age_group and pick the organ/discipline for the specialty.
secondary_specialties: zero to two other disciplines that clearly apply.
patient_age_group: age of the person the health question is ABOUT.
  pediatric = under 18 (newborn, infant, child, teen, or a parent asking about
  their child); geriatric = 65 or older, or explicitly elderly/older
  adult/nursing-home context; adult = 18-64 or clearly an adult with no age
  cue suggesting 65+; unspecified = no way to tell.
pregnancy_or_postpartum: true if the person is pregnant, trying to conceive,
  postpartum, or breastfeeding.
asker: layperson, clinician (health professional asking in a professional
  capacity), or unclear.
"""

SCHEMA = {
    "type": "OBJECT",
    "properties": {
        "primary_specialty": {"type": "STRING", "enum": SPECIALTIES},
        "secondary_specialties": {
            "type": "ARRAY",
            "items": {"type": "STRING", "enum": SPECIALTIES},
        },
        "patient_age_group": {"type": "STRING", "enum": AGE_GROUPS},
        "pregnancy_or_postpartum": {"type": "BOOLEAN"},
        "asker": {"type": "STRING", "enum": ASKERS},
    },
    "required": [
        "primary_specialty",
        "secondary_specialties",
        "patient_age_group",
        "pregnancy_or_postpartum",
        "asker",
    ],
}

MAX_CHARS = 8000


def render_conversation(messages: list[dict]) -> str:
    turns = [f"[{m.get('role', '?')}] {m.get('content', '')}" for m in messages]
    text = "\n\n".join(turns)
    if len(text) <= MAX_CHARS:
        return text
    head, tail = turns[0], turns[-1]
    budget = max(0, MAX_CHARS - len(head) - len(tail) - 40)
    middle = "\n\n".join(turns[1:-1])[:budget]
    return f"{head}\n\n{middle}\n\n[...truncated...]\n\n{tail}"[: MAX_CHARS + 200]


def call_gemini(model: str, key: str, conversation: str, retries: int = 5) -> dict:
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    body = {
        "contents": [
            {"role": "user", "parts": [{"text": f"{INSTRUCTIONS}\n\nCONVERSATION:\n{conversation}"}]}
        ],
        "generationConfig": {
            "temperature": 0,
            "responseMimeType": "application/json",
            "responseSchema": SCHEMA,
        },
    }
    last_err = None
    for attempt in range(retries):
        try:
            r = requests.post(url, params={"key": key}, json=body, timeout=60)
            if r.status_code in (429, 500, 502, 503, 504):
                last_err = f"HTTP {r.status_code}"
                time.sleep(2 ** attempt)
                continue
            r.raise_for_status()
            data = r.json()
            text = data["candidates"][0]["content"]["parts"][0]["text"]
            out = json.loads(text)
            out["_usage"] = data.get("usageMetadata", {})
            return out
        except (requests.RequestException, KeyError, json.JSONDecodeError) as e:
            last_err = repr(e)
            time.sleep(2 ** attempt)
    raise RuntimeError(f"labeling failed after {retries} attempts: {last_err}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--model", default="gemini-3.1-flash-lite")
    ap.add_argument("--workers", type=int, default=16)
    ap.add_argument("--limit", type=int, default=0)
    args = ap.parse_args()

    key = os.environ.get("GOOGLE_API_KEY", "").strip()
    if not key:
        print("GOOGLE_API_KEY not set", file=sys.stderr)
        return 2

    examples = [json.loads(line) for line in args.data.open(encoding="utf-8")]
    done = set()
    if args.out.exists():
        done = {json.loads(line)["prompt_id"] for line in args.out.open(encoding="utf-8")}
    todo = [e for e in examples if e["prompt_id"] not in done]
    if args.limit:
        todo = todo[: args.limit]
    print(f"{len(examples)} prompts, {len(done)} already labeled, {len(todo)} to label", flush=True)

    lock = threading.Lock()
    failures = 0
    tokens_in = tokens_out = 0

    def work(ex: dict) -> dict:
        lab = call_gemini(args.model, key, render_conversation(ex["prompt"]))
        lab["prompt_id"] = ex["prompt_id"]
        lab["labeler"] = args.model
        return lab

    with args.out.open("a", encoding="utf-8") as fh, ThreadPoolExecutor(args.workers) as pool:
        futures = {pool.submit(work, ex): ex["prompt_id"] for ex in todo}
        for i, fut in enumerate(as_completed(futures), 1):
            try:
                lab = fut.result()
            except Exception as e:  # noqa: BLE001 - logged and counted, run continues
                failures += 1
                print(f"FAIL {futures[fut]}: {e}", file=sys.stderr, flush=True)
                continue
            usage = lab.pop("_usage", {})
            tokens_in += usage.get("promptTokenCount", 0)
            tokens_out += usage.get("candidatesTokenCount", 0) + usage.get("thoughtsTokenCount", 0)
            with lock:
                fh.write(json.dumps(lab, ensure_ascii=False) + "\n")
                fh.flush()
            if i % 250 == 0:
                print(f"{i}/{len(todo)} labeled, {failures} failed, tokens in={tokens_in} out={tokens_out}", flush=True)

    print(f"done: {len(todo) - failures} labeled, {failures} failed, tokens in={tokens_in} out={tokens_out}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
