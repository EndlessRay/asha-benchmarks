# How the frozen configuration was chosen (HealthBench Professional ladder, 16 to 21 Sep 2026)

The frozen Apex-J configuration was chosen on a stratified 300-item slice of HealthBench Professional, one change
at a time against an incumbent. `DECISION_RULE.md` is the rule, verbatim from DNAi's protocol; `LEDGER.md` is every
arm the ladder ran, with its paired difference, gates and decision.

## What to know when reading the ledger

- **Timing.** The rule was committed on 17 September 2026 at 01:39 EDT. The first composer comparisons (the stage-0
  arms that compared Claude Fable 5.1 and GPT-6 Astra as composer) ran on 16 and 17 September, before that commit; the
  rule was applied to them when it was written. Every later arm ran after it.
- **Grading.** The ledger is as first graded, with each criterion shown without its point value. The paper grades with
  OpenAI's reference rendering (`../../healthbench-reference-rendering-2026-10-31/`), so ledger numbers differ from
  the paper's.
- **The holdout harm gate.** As first graded, the chosen configuration exceeded the rule's 2-point harm limit on the
  225 holdout items (16.5% against 14.0%, +2.5, with three trials per side after a miss at two). It was frozen
  anyway. With the reference rendering the same answers read 15.1% against 13.6% (+1.5) under the official grader
  and 8.6% against 11.2% under Claude Opus 4.8
  (`../../healthbench-reference-rendering-2026-10-31/results/hbp_readouts/points__hold_L9_vs_astra.json`).
- **Pins.** Rows marked "PIN DIFFERS" compare arms run on different server builds; the protocol pairs arms only on
  the same build, so those rows are records.
