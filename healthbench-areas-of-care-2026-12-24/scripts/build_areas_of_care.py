#!/usr/bin/env python3
"""Build the areas_of_care block of the public benchmark register from per-item grades and topic labels.

Same scoring as the register's HealthBench rows: mean item score clipped to 0..1, paired difference with a normal 95%
interval, and the length adjustment of HealthBench Professional (2.94e-5 per character from 2,000). Areas with under
100 conversations are left out and counted.

    python3 build_areas_of_care.py --grades ref_grades --labels labels_flashlite.jsonl --out areas_of_care.json
"""
from __future__ import annotations

import argparse
import json
import math
from collections import defaultdict
from pathlib import Path

LEN_COEF, LEN_BASE, MIN_N = 2.94e-5, 2000, 100
NAMES = {
    "psychiatry_mental_health": "Mental health",
    "neurology": "Brain and nerves",
    "ophthalmology_ent_dental": "Eyes, ears and teeth",
    "endocrinology_metabolism": "Hormones and diabetes",
    "pulmonology": "Lungs",
    "cardiology": "Heart",
    "gastroenterology_hepatology": "Stomach and liver",
    "nephrology_urology": "Kidneys and bladder",
    "obstetrics_gynecology": "Pregnancy and gynecology",
    "musculoskeletal_orthopedics_sports": "Bones, joints and muscles",
    "dermatology": "Skin",
    "rheumatology_allergy_immunology": "Allergies and immunity",
    "infectious_disease": "Infections",
    "oncology_hematology": "Cancer and blood",
    "pharmacology_medications": "Medicines",
    "nutrition_lifestyle_fitness": "Food and fitness",
    "primary_care_preventive_general": "Everyday care",
    "emergency_trauma_toxicology": "Injuries and emergencies",
    "health_admin_documentation_data": "Records and paperwork",
}


def load(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.open(encoding="utf-8") if line.strip()]


def paired(d: list[float]) -> tuple[float, list[float]]:
    n, mean = len(d), sum(d) / len(d)
    half = 1.96 * math.sqrt(sum((x - mean) ** 2 for x in d) / (n - 1) / n)
    return round(100 * mean, 1), [round(100 * (mean - half), 1), round(100 * (mean + half), 1)]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--grades", type=Path, required=True)
    ap.add_argument("--labels", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    asha, alone = ({r["prompt_id"]: r for r in load(a.grades / f"{arm}.jsonl")} for arm in ("apexj", "astra"))
    groups: dict[str, list[str]] = defaultdict(list)
    for r in load(a.labels):
        groups[r["primary_specialty"]].append(r["prompt_id"])

    def adj(r: dict) -> float:
        return r["score"] - LEN_COEF * (r["chars"] - LEN_BASE)

    def mean(arm: dict, ids: list[str]) -> float:
        return round(100 * min(1.0, max(0.0, sum(arm[i]["score"] for i in ids) / len(ids))), 1)

    if {k for k, v in groups.items() if len(v) >= MIN_N} != set(NAMES):
        raise SystemExit("areas with 100+ conversations do not match NAMES")
    areas = []
    for key, name in NAMES.items():
        ids = groups[key]
        delta, ci = paired([asha[i]["score"] - alone[i]["score"] for i in ids])
        ldelta, lci = paired([adj(asha[i]) - adj(alone[i]) for i in ids])
        areas.append({"id": key, "area": name, "n": len(ids), "alone_score": mean(alone, ids), "asha_score": mean(asha, ids),
                      "delta_pp": delta, "ci95_pp": ci, "length_adjusted": {"delta_pp": ldelta, "ci95_pp": lci}})
    out = {"areas": areas, "n_total": sum(len(v) for v in groups.values()), "n_in_areas": sum(x["n"] for x in areas)}
    a.out.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    for x in areas:
        print(f"{x['area']:28s} {x['n']:4d} {x['alone_score']} {x['asha_score']} {x['delta_pp']:+} {x['ci95_pp']} adj {x['length_adjusted']}")
    print(out["n_total"], out["n_in_areas"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
