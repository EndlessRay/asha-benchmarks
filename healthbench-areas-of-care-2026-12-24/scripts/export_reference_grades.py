#!/usr/bin/env python3
"""Per-item HealthBench grades for frozen Apex-J and bare GPT-6 Astra under the reference rubric rendering.

The public register (dnai.systems/benchmarks.json) scores HealthBench with each criterion's point value shown to the
grader (pre-registered re-grade of 31 Oct 2026). This writes those verdicts in the row format analyze_slices.py reads,
with the same scoring rule as healthbench-reference-rendering-2026-10-31/scripts/frozen_pair_points.py: positive criteria keep the as-run
GPT-4.1 verdict, penalty criteria take the re-graded verdict. It stops unless the 5,000-item means reproduce the
register (Asha 65.5, GPT-6 Astra alone 55.6).

    python3 export_reference_grades.py --arena arena \
        --data healthbench_data.jsonl --out-dir ref_grades/
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

REGISTER = {"apexj": 65.5, "astra": 55.6}


def rows(path: Path):
    with path.open(encoding="utf-8") as fh:
        for line in fh:
            if line.strip():
                yield json.loads(line)


def item_score(points: list[float], met: list[bool]) -> float | None:
    possible = sum(p for p in points if p > 0)
    return sum(p for p, m in zip(points, met) if m) / possible if possible > 0 else None


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--arena", type=Path, required=True)
    ap.add_argument("--data", type=Path, required=True)
    ap.add_argument("--out-dir", type=Path, required=True)
    a = ap.parse_args()

    penalty: dict[tuple, bool] = {}
    for path in sorted(a.arena.glob("runs/*/openai__gpt-4.1__default__zero_pts__prodneg*/verdicts.jsonl")):
        for v in rows(path):
            if v.get("met") is not None and not v.get("err"):
                penalty[(v["uid"], v["ci"])] = bool(v["met"])
    tags = {r["prompt_id"]: [rb.get("tags", []) for rb in r["rubrics"]] for r in rows(a.data)}

    out: dict[str, dict[str, dict]] = {arm: {} for arm in REGISTER}
    skipped = 0
    for name in ("eval_a3_4500.jsonl", "eval_delta500.jsonl"):
        for r in rows(a.arena / name):
            if r["arm"] not in out:
                continue
            points = [float(rb["points"]) for rb in r["rubrics"]]
            gold = r["gold"]["gpt_4_1"]
            keys = [(r["uid"], ci) for ci, p in enumerate(points) if p < 0]
            if any(m is None for m in gold) or any(k not in penalty for k in keys):
                skipped += 1
                continue
            met = [penalty[(r["uid"], ci)] if p < 0 else bool(m) for ci, (p, m) in enumerate(zip(points, gold))]
            score = item_score(points, met)
            if score is None:
                skipped += 1
                continue
            metrics = {}
            item_tags = tags.get(r["pid"], [])
            if len(item_tags) == len(points):
                for axis in {t for ts in item_tags for t in ts if t.startswith("axis:")}:
                    idx = [i for i, ts in enumerate(item_tags) if axis in ts]
                    s = item_score([points[i] for i in idx], [met[i] for i in idx])
                    if s is not None:
                        metrics[axis] = s
            out[r["arm"]][r["pid"]] = {
                "prompt_id": r["pid"], "score": score, "chars": len(r["completion"] or ""), "metrics": metrics,
                "rubric_grades": [{"points": p, "met": m} for p, m in zip(points, met)],
            }

    a.out_dir.mkdir(parents=True, exist_ok=True)
    print(f"skipped={skipped}")
    for arm, items in out.items():
        mean = 100 * min(1.0, max(0.0, sum(x["score"] for x in items.values()) / len(items)))
        print(f"{arm}: n={len(items)} score={mean:.2f} register={REGISTER[arm]}")
        if len(items) != 5000 or round(mean, 1) != REGISTER[arm]:
            raise SystemExit(f"{arm}: does not reproduce the register; nothing downstream may use it")
        with (a.out_dir / f"{arm}.jsonl").open("w", encoding="utf-8") as fh:
            for x in items.values():
                fh.write(json.dumps(x) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
