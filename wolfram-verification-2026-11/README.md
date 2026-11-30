# Independent computation of the paper's statistics with Wolfram|Alpha (28 Nov 2026)

Every P value, confidence interval and kappa below was computed by Wolfram|Alpha, a computation engine outside
DNAi's code and outside any language model, from numbers taken directly from the public files in this repository.
78 of 78 match the values printed in the manuscript at the precision it prints them.

## How it works

1. `verify_with_wolfram.py` reads the public per-item files and reduces each comparison to the numbers its test
   needs: counts, the mean and standard deviation of the paired differences, and n. This step only counts and
   averages; it calls no model.
2. Each test is sent to the Wolfram|Alpha Full Results API as one Wolfram Language expression, for example
   `N[2 CDF[StudentTDistribution[999], -16.3...], 4]` for a paired t test, `N[2 CDF[BinomialDistribution[19, 1/2], 2], 4]`
   for an exact sign test, or the Wilson and Cohen formulas written out in full. Fisher's exact test is built from
   Wolfram's hypergeometric probabilities.
3. Each result is compared with the manuscript's value at its printed precision.

Every query and Wolfram's full response are in `wolfram_responses.jsonl`; the comparison is in `LEDGER.md` and
`ledger.json`.

## Reproduce

```bash
WOLFRAM_ALPHA_APPID=<your own AppID> python3 verify_with_wolfram.py .. out
```

A free non-commercial AppID from developer.wolframalpha.com is enough (the run makes about 100 queries). The
script downloads the public HealthBench Hard file from OpenAI and needs only the Python standard library.

## Coverage

| Area | Checks |
|---|---|
| HealthBench 5,000, Hard and the 500-item sample (Table 1): differences, paired t tests, 95% intervals | 24 |
| Severe-harm conversations (2 against 17), panel sign test, June tier ladder sign tests | 4 |
| HealthBench Professional rows, red-team items, physician-written answers | 28 |
| MedQA: exact McNemar tests and the paired interval | 5 |
| Psychosis-bench: scenario sign tests (May, 28 Oct, flag-off with both judges), Wilson intervals, Fisher tests against frontier models | 10 |
| Physician rating: Cohen kappas and Wilson intervals | 7 |

## Notes

- HealthBench Professional per-item data are not public (the dataset card asks users not to reveal its examples),
  so those rows start from the public aggregate readouts (n, mean difference, standard error) in
  `../healthbench-reference-rendering-2026-10-31/results/hbp_readouts/`; Wolfram computes the test and interval.
- The Fisher tests against Claude Sonnet 4.5 and Gemini 3.6 Flash use the turn counts printed in the manuscript;
  the two physician-majority intervals use the counts in `../healthbench-physician-rating-2026-11/`.
- Not covered, because Wolfram|Alpha does not resample data: the bootstrap intervals (scenario bootstrap on
  psychosis-bench, the Hard harm-rate difference, the panel score interval, the open judge's F1 interval) and
  Fleiss' kappa. Those are recomputed by the reproduction scripts in their own folders.
