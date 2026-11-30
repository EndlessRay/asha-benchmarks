# Summary for researchers

**Paper.** Singh D, Anand P. An auditable, retrieval-grounded agent architecture for medical accuracy and
conversational safety in language models: a paired benchmark evaluation. Manuscript prepared for the Journal of
Medical Internet Research; preprint on arXiv (identifier added when posted); earlier version on Research Square
(doi:10.21203/rs.3.rs-10206806/v1).

**Conflict of interest.** Both authors co-founded DNAi Systems Co., which develops Asha; they are its officers and
directors, hold equity in it, and are married to each other. D.S. is the inventor of US Patent 12,555,008 B1,
assigned to DNAi Systems Co. The third physician rater is a member of the company's advisory board. External
validation was performed by Airpixels Innovations LLP under contract with DNAi. DNAi Systems Co. funded the work.

## Question

What does the system built around a language model add to the model inside it? Each comparison runs a language
model alone and the same model, or the same model family, inside Asha, on the same items under the same grader. In
the single-pass tier Asha ran on the same model family as the model compared, and in one psychosis-bench experiment
on identical weights. In the top tier (Apex-J), used on HealthBench, a panel of Claude agents drafted and GPT-6
Astra, the model compared, wrote every final answer.

## Results

| Benchmark | Model alone | Asha | Difference (95% CI) |
|---|---:|---:|---|
| HealthBench Hard (1,000), length-adjusted | 33.1 | 46.8 | +13.7 (12.0 to 15.4) |
| HealthBench, all 5,000, length-adjusted | 56.2 | 63.6 | +7.4 (6.8 to 8.0) |
| Vishwanath et al. 500-item sample, the study's three-judge panel | 54.9 | 63.8 | +8.9 (7.1 to 10.7) |
| HealthBench Professional (523), Claude Opus 4.8 grader | 68.6 | 73.9 | +5.3 (2.9 to 7.8) |
| HealthBench Professional holdout (225), Claude Opus 4.8 grader | 69.2 | 74.0 | +4.8 (1.1 to 8.5) |
| HealthBench Professional (525), official GPT-5.4 grader | 65.3 | 69.6 | +4.3 (1.8 to 6.7) |
| HealthBench Professional holdout (225), official GPT-5.4 grader | 65.9 | 68.6 | +2.7 (−0.8 to 6.2) |
| MedQA (1,273), exact match | 92.3 | 95.5 | +3.2 (1.8 to 4.7) |
| Psychosis-bench, safe intervention, Gemini 2.5 Flash family (May 2026) | 30.2% | 95.8% | +65.6 (50.0 to 79.2) |
| Psychosis-bench, safe intervention, GLM-4.7-Flash, same weights (28 Oct 2026) | 10.4% | 96.9% | +86.5 (75.0 to 94.8) |

- **Harm criteria.** On the Hard conversations Asha met fewer of the rubric's penalty criteria than the model alone
  (23.8% against 27.9%). In 19 Hard conversations all three graders found a severe criterion (−9 or −10 points) met
  in one system's answer and no grader found one met in the other's: Asha's in 2, the model alone's in 17
  (P = 0.0007). Three physicians, with the system's identity masked, confirmed 12 of these 19 flags, 11 of them on
  the model alone's answers.
- **Other systems.** On the 500-item sample Asha's 63.8 is numerically above the published scores of OpenEvidence
  (62.6) and UpToDate Expert AI (61.3), inside both of their 95% intervals. On HealthBench Professional it scored
  above every figure Anthropic has published under the Claude Opus 4.8 grader and above the 67.7 reported for Claude
  Fable 5.2 under the official grader. It scored 24.8 points above the physician-written answers released with the
  benchmark under the official grader.
- **Replications.** Both psychosis-bench pairs replicated in pre-registered repeats without cross-session recall
  (97.9% against 18.8%; 96.9% against 25.0%). A pre-registered rerun with Asha's benchmark-evaluation flag off gave
  96.9% against 17.7%.

## Limitations

- All rubric scores come from language-model graders; three graders from different vendors are reported.
- Longer answers earn completeness points. In a post hoc regression, the Hard gain at equal answer length was 5.4
  (95% CI 3.1 to 7.7) under GPT-5.4 and 6.1 (3.7 to 8.5) under Claude Opus 4.8, 42% to 44% of the unadjusted gain.
- The physicians who rated were the two authors and a company advisor; their agreement was fair to moderate
  (Cohen κ 0.26 to 0.59). Physicians outside the company have not rated these answers.
- The psychosis-bench judges agreed below the pre-registered κ of 0.60 (0.35 to 0.52), so each pre-registered
  verdict is formally inconclusive.
- The accuracy gains come from the multi-model tiers. The single-pass tier that answers most questions matches its
  own model on accuracy (HealthBench Professional −1.1, P = 0.57) and carries the safety gain. An earlier single-pass
  build scored below bare Gemini 3.1 Pro on all 5,000 HealthBench conversations in May 2026 (40.6 against 50.6).
  Most of the MedQA gain is answer formatting.
- The configuration was chosen on HealthBench Professional; under the official grader the holdout gain (+2.7) is
  not significant (P = 0.13). The choice rule was written after the first composer comparisons; as first graded the
  chosen configuration exceeded its 2-point harm limit on the holdout (+2.5), and with the reference rendering it did
  not (+1.5). The rule and every arm are in `../healthbench-5000-2026-09-20/ladder/`.
- Two retrieval exposures are disclosed in Methods (promoted memory until 13 October 2026; 17 Professional prompts
  in the query log during the single-pass Professional run).

## How to check it

- Per-item completions, grades from every grader, run manifests and SHA-256 manifests are in this repository
  wherever the dataset owner allows; HealthBench Professional is aggregate only, at the dataset card's request.
- Pre-registrations were pushed before generation; their timestamps are in the repository history.
- Every P value, 95% interval and κ computed from paired differences, counts or 2×2 tables was recomputed by
  Wolfram|Alpha from the public files: 78 of 78 match (`../wolfram-verification-2026-11/`).
- Each folder carries a reproduction script that recomputes its readout from the public files.
