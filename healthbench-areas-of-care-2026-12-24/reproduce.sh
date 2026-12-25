#!/usr/bin/env bash
# Recompute areas_of_care.json. Needs python3 and curl. Usage: bash reproduce.sh
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
SRC="$HERE/../healthbench-reference-rendering-2026-10-31/frozen-5000"
WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT
curl -sSL -o "$WORK/oss_eval.jsonl" https://openaipublic.blob.core.windows.net/simple-evals/healthbench/2025-05-07-06-14-12_oss_eval.jsonl
mkdir -p "$WORK/arena"
for f in eval_a3_4500 eval_delta500; do gunzip -c "$SRC/$f.jsonl.gz" > "$WORK/arena/$f.jsonl"; done
for f in "$SRC"/verdicts/*.verdicts.jsonl.gz; do
  b="$(basename "$f" .verdicts.jsonl.gz)"
  mkdir -p "$WORK/arena/runs/${b%%__*}/${b#*__}"
  gunzip -c "$f" > "$WORK/arena/runs/${b%%__*}/${b#*__}/verdicts.jsonl"
done
python3 "$HERE/scripts/export_reference_grades.py" --arena "$WORK/arena" --data "$WORK/oss_eval.jsonl" --out-dir "$WORK/grades"
python3 "$HERE/scripts/build_areas_of_care.py" --grades "$WORK/grades" --labels "$HERE/labels.jsonl" --out "$WORK/areas.json"
cmp "$WORK/areas.json" "$HERE/areas_of_care.json" && echo "areas_of_care.json reproduced exactly"
