# HealthBench by area of care (24 Dec 2026)

The 5,000 HealthBench conversations sorted into 19 areas of care, Asha Apex-J against GPT-6 Astra alone. GPT-4.1
grader, reference rubric rendering, the same per-item grades as `../healthbench-reference-rendering-2026-10-31/`.
Asha scored higher in all 19 areas; every 95% interval is above zero, with and without length adjustment.

| File | What it is |
|---|---|
| `areas_of_care.json` | Scores, paired differences and 95% intervals per area |
| `labels.jsonl` | One area label per HealthBench `prompt_id` (also age group, pregnancy and asker role) |
| `scripts/` | Labeler, per-item export and the table builder |
| `reproduce.sh` | Recomputes `areas_of_care.json` from this repository and the public HealthBench data |

## Limits

- Planned after the run, not pre-registered. Intervals are not corrected for 19 comparisons. One run per arm.
- Gemini 3.1 Flash-Lite assigned the labels from the conversation text alone. No clinician has checked them all.
- Two groups with fewer than 100 conversations (22 in total) are left out.
- The gain is smallest in injuries and emergencies: +5.4, or +2.3 [0.5, 4.1] length-adjusted.
- Results are for Apex-J, the top tier, which answers a small share of production questions.
