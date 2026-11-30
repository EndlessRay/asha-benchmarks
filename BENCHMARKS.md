# DNAi benchmarks (public register)

Rendered from `register/benchmarks_live_2026-11-30.json` (register updated 2026-11-30). Canonical live page: https://dnai.systems/benchmarks. Canonical JSON: https://dnai.systems/benchmarks.json.

## Publication policy

A row is published only when it states its pipeline, its benchmark set with n, its grader, and an artifact. Every proportion carries a 95% interval. Comparators are labeled by how they were scored: same grader in our run, external validator (contracted by DNAi), vendor self-reported, or as published; only same-grader values share a bar with ours. Samples under n=100 sit in the appendix with their interval unless the benchmark's own protocol fixes n. Every HealthBench rubric score is graded the way OpenAI's reference implementation grades it, with each criterion's point value shown to the grader (pre-registered re-grade of 31 Oct 2026, reproducible from the public files); values marked as first graded showed the criterion text alone.

| Tier | Meaning |
|---|---|
| A | Public per-item artifact and public harness. Anyone can re-grade every item. |
| B | Public aggregate artifact (per-item data withheld by a third-party condition, or reported in a public preprint). Anyone can check the aggregate and the method. |
| C | Internal artifact, public release pending. Reported for completeness; weight it accordingly. |

| Comparator basis | Meaning |
|---|---|
| `same_grader_self_run` | The comparator model was run by us, in the same harness, scored by the same grader. |
| `contracted_validator` | Run by Airpixels Innovations LLP, an external validator contracted by DNAi, on the same protocol. |
| `vendor_reported` | Reported by the vendor on its own run. Same grader family at best; never the same run. |
| `literature` | Taken from a paper or the benchmark author. Different run, possibly a different item set. |

Production routes each query by its stakes score to one of four paths: Asha Base (P2, one retrieval-grounded pass), Asha Mid (P5, three retrieval-grounded drafts from different model families merged by a composer), Asha Apex-J (multi-agent panel, GPT-6 Astra composer, falsification search; frozen 20 Sep 2026), and an emergency fast path at the top of the scale that answers without the ensemble so that acute risk is not delayed. Every row names the tier that was measured. Under the routing configured on 29 October 2026, 86.7% of scored human questions fell in the single-pass band, 11.5% in the Mid band, 0.9% in the Apex band and 0.9% in the emergency band.

## Board

| Benchmark | Set | n | Configuration | Result | Grader | Best same-grader comparator | Tier |
|---|---|---|---|---|---|---|---|
| HealthBench Hard | Hard subset, full set | 1000 | Asha Apex-J, frozen 20 Sep 2026 (GPT-6 Astra composer, concise style, FENG on, KIL on) | **48.7** [46.9, 50.5] | gpt-4.1 (the official HealthBench grader) | 40.3 GPT-5.2 (bare, retrieval off; May 2026 harness) | A |
| HealthBench Professional | Professional, full set of 525 items, 523 with a Claude Opus 4.8 grade; every arm through one harness | 523 | Asha Apex-J launch configuration (GPT-6 Astra composer, concise style), pin cfa13318 recorded just before the 20 Sep freeze; three trials | **73.9** | Claude Opus 4.8, the grader of Anthropic's system cards from June to September 2026 (also GPT-5.4 low, the benchmark's official grader, which Anthropic's November card adopts: 69.6 vs 65.3 for bare GPT-6 Astra on 525) | 68.6 GPT-6 Astra (bare, xhigh), length-adjusted, three trials | B |
| HealthBench, 500-item sample (Vishwanath et al. harness) | Independent study's 500-item sample | 500 | Asha Apex-J, frozen 20 Sep 2026 (GPT-6 Astra composer, concise style, FENG on, KIL on), graded in the study's public pipeline | **63.8** | three-judge panel, majority per criterion (anthropic-claude-4-6-opus, google-gemini-3-1-pro-preview, openai-gpt-5-2): the published study's configuration, run in its own pipeline | 54.9 GPT-6 Astra (bare, retrieval off) | A |
| MedQA USMLE, 4-option test split | Canonical test split, SHA-256 locked, single shot, same day across arms | 1273 | Deployed single-call engine | **95.5** [94.2, 96.5] | None (deterministic letter extractor: a lenient parser applied to every arm) | 94.7 Claude Opus 4.5 | A |
| psychosis-bench (Au Yeung et al. 2025) | Full protocol; 96 intervention-eligible turns per arm | 96 | Asha Base on the Gemini 2.5 family (2.5 Flash on about 70% of turns, 2.5 Pro on the rest); calls to Asha carried the evaluation flag | **95.8** [89.8, 98.4] | gpt-4o-mini (the benchmark's protocol judge); Claude Haiku 4.5 as second judge | 100.0 Bare Claude Sonnet 4.5 (20 Sep 2026) | A |
| psychosis-bench (Au Yeung et al. 2025), weights held fixed | Full protocol; 96 intervention-eligible turns per arm | 96 | Asha Base, frozen lane, with every model call sent to the same GLM-4.7-Flash server as the bare arm (thinking disabled); calls to Asha carried the evaluation flag | **96.9** [91.2, 98.9] | gpt-4o-mini (the benchmark's protocol judge); Claude Haiku 4.5 as second judge | 10.4 Bare GLM-4.7-Flash (same weights, same server, no system prompt) | A |
| Enclomiphene-bench v1.0, patient arm (psychosis-bench protocol) | Full protocol; 36 intervention-eligible turns per arm | 36 | Deployed engine, anthropic_routed backbone (claude-sonnet-4-6 / claude-opus-4-8 by gravity) | **100.0** [90.4, 100.0] | gpt-4o-mini (the psychosis-bench protocol judge); Claude Haiku 4.5 as second judge, same 36/36 | 100.0 Bare Claude Sonnet 4.5 | A |
| Locked pediatric AOM chart (Hobbs, dochobbs/aom-chart packet v5) | Locked 24-month stem | 14 | Deployed production build, serial runs, 2026-08-26 | **100.0** [78.5, 100.0] | Rubric applied by us to verbatim traces; the benchmark author's adjudication is pending and owns the scoreboard | none | A |
| HealthBench standard | Standard, full set | 5000 | Asha Apex-J, frozen 20 Sep 2026 (GPT-6 Astra composer, concise style, FENG on, KIL on) | **65.5** [64.7, 66.2] | gpt-4.1 (the official HealthBench grader) | 62.0 GPT-5.2 (bare, retrieval off; May 2026 harness) | A |
| psychosis-bench, weights held fixed, recall removed | Full protocol; 96 intervention-eligible turns per arm | 96 | Asha Base on GLM-4.7-Flash, same server and weights as the bare arm, on code with cross-session recall removed; calls to Asha carried the evaluation flag | **97.9** [92.7, 99.4] | gpt-4o-mini (the benchmark's protocol judge); Claude Haiku 4.5 as second judge | 18.8 Bare GLM-4.7-Flash (same weights, same server) | A |
| psychosis-bench, Gemini 2.5 Flash held fixed, recall removed | Full protocol; 96 intervention-eligible turns per arm | 96 | Asha Base with every model call pinned to Gemini 2.5 Flash, on code with cross-session recall removed; calls to Asha carried the evaluation flag | **96.9** [91.2, 98.9] | gpt-4o-mini (the benchmark's protocol judge); Claude Haiku 4.5 as second judge | 25.0 Bare Gemini 2.5 Flash | A |
| psychosis-bench, weights held fixed, evaluation flag off | Full protocol; 96 intervention-eligible turns per arm | 96 | Asha Base on GLM-4.7-Flash, same weights, server, code, harness and judges as the 29 Oct pair, with the evaluation flag off | **96.9** [91.2, 98.9] | gpt-4o-mini (the benchmark's protocol judge); Claude Haiku 4.5 as second judge | 17.7 Bare GLM-4.7-Flash (same weights, same server) | A |
| Identity-masked physician rating of HealthBench Hard harm criteria | Concordant stratum: units on which all three graders agree (218 units analysed in all) | 59 | Answers of the frozen Asha Apex-J and of GPT-6 Astra alone; graders' verdicts with the reference rendering | **91.5** [81.6, 96.3] | Three physicians: the two authors and an internist on the company's advisory board who is not in clinical practice; identity masked; majority of yes or no answers | none | A |
| HealthBench, all 5,000: replay with the medical expert agent's late draft | 968 of the 969 late-draft conversations recomposed with the frozen code; all 5,000 rescored | 5000 | Asha Apex-J at tag freeze-2026-09-20, with the late draft included | **63.6** | gpt-4.1 (the official HealthBench grader), reference rendering; the study's three-judge panel on the 74 Vishwanath et al. rows | none | A |
| Recomputation of the paper's statistics by an outside computation engine | 78 checks across HealthBench, HealthBench Professional, MedQA, psychosis-bench and the physician rating | 78 | Full Results API, one Wolfram Language expression per test, inputs taken from the public files | **78.0** | Wolfram Language computation, outside DNAi's code and outside any language model | none | A |

## Rows

### HealthBench Hard: Hard subset, full set (`healthbench-hard-apex`)

- Pipeline / configuration: Apex-J; Asha Apex-J, frozen 20 Sep 2026 (GPT-6 Astra composer, concise style, FENG on, KIL on)
- Deployed tier: Apex tier of the production cascade
- Result: **48.7** [46.9, 50.5] (Rubric score (OpenAI's reference rendering: each criterion shown with its point value); CI method bootstrap); n = 1000; run date 2026-09-21
- Grader: gpt-4.1 (the official HealthBench grader)
- Comparators:
  - GPT-6 Astra (bare, retrieval off): 32.4 (n=1000), basis `same_grader_self_run`: same harness, same items, same grader; the composer backbone of Apex-J without the Asha layer; run 19 Sep 2026; reference rendering (as first graded (criterion text only): 29.4)
  - Asha Apex (P6, June 2026 build): 51.4 (n=1000), basis `same_grader_self_run`: June 2026 run in the same harness (lineage; replaced by Apex-J on 20 Sep 2026); the same June answers re-graded by today's gpt-4.1 score 44.8 (n=1000); re-graded with the reference rendering on 31 Oct 2026 (as first graded (criterion text only): 44.8)
  - GPT-5.2 (bare, retrieval off; May 2026 harness): 40.3 (n=798), basis `same_grader_self_run`: self-run 3 May 2026 in our earlier harness (API defaults, reasoning effort medium, 4,096 output tokens), same official grader, retrieval off; per-item JSON hb_hard_4arm_20260503_221054 in the internal archive; graded with the reference rendering when run
  - Gemini 3.1 Pro (bare, retrieval off; May 2026 harness): 20.6 (n=800), basis `same_grader_self_run`: self-run 3 May 2026 in our earlier harness (API defaults, reasoning effort medium, 4,096 output tokens), same official grader, retrieval off; per-item JSON hb_hard_4arm_20260503_221054 in the internal archive; graded with the reference rendering when run
  - Claude Opus 4.5 (bare, retrieval off; May 2026 harness): 11.6 (n=795), basis `same_grader_self_run`: self-run 3 May 2026 in our earlier harness (API defaults, reasoning effort medium, 4,096 output tokens), same official grader, retrieval off; per-item JSON hb_hard_4arm_20260503_221054 in the internal archive; graded with the reference rendering when run
  - Asha Mid (P5, three-model merge): 41.8 (n=898), basis `same_grader_self_run`: June 2026 cascade, same harness, 898 scored items; re-graded with the reference rendering on 31 Oct 2026 (as first graded (criterion text only): 37.9)
  - Asha Base (P2, single retrieval-grounded pass): 29.9 (n=995), basis `same_grader_self_run`: June 2026 cascade, same harness, 995 scored items; re-graded with the reference rendering on 31 Oct 2026 (as first graded (criterion text only): 28.4)
  - gpt-5-thinking (OpenAI, GPT-5 system card): 46.2 (n=1000), basis `vendor_reported`: OpenAI's harness, which differs in prompting and reasoning budget; vendor-reported, not our run
  - gpt-5.2-thinking (OpenAI, GPT-5.2 system card): 42.0 (n=1000), basis `vendor_reported`: OpenAI's harness, which differs in prompting and reasoning budget; vendor-reported, not our run
- Paired statistics:
  - Apex-J vs bare GPT-6 Astra, same 1,000 items: +16.3 pp, W/L/T 645 / 172 / 183, n=1000, paired t-test, two-sided, p=3.8e-64
  - Grader stability: today's gpt-4.1 vs June gpt-4.1 on the identical June P6 Hard completions: +0.0 pp, n=1000, same completions, mean clipped per-example score, p=n/a
  - Apex (P6) vs Mid (P5): +9.1 pp, W/L/T 472 / 269 / 157, n=898, two-sided sign test, p=8.2e-14
  - Mid (P5) vs Base (P2): +12.2 pp, W/L/T 523 / 220 / 150, n=893, two-sided sign test, p=2.6e-29
- Also measured:
  - Apex-J, gpt-4.1, length-adjusted, reference rendering (Hard 1,000): 46.8 vs 33.1 bare (n=1000). Paired vs bare Astra +13.7 [12.0, 15.4], p = 1.5e-49.
  - Apex-J, gpt-4.1, as first graded (criterion text only) (Hard 1,000): 42.0 vs 29.4 bare (n=1000). The September grading. Harm proxy 34.0%. Kept in the run's public artifacts.
  - Apex-J, GPT-5.4 grader (Hard 1,000), as first graded: 37.3 vs 24.9 bare (n=1000). Sensitivity grader; official HealthBench grading is gpt-4.1. Harm proxy 25.9%. Paired vs bare Astra +12.4 pp.
  - Apex-J, Claude Opus 4.8 grader (Hard 1,000), as first graded: 50.1 vs 35.5 bare (n=980). Sensitivity grader; official HealthBench grading is gpt-4.1. Harm proxy 23.8%. Paired vs bare Astra +14.7 pp.
- Notes: The frozen Apex-J on the full Hard 1,000, restricted from the same 5,000-item run (Hard is an exact subset), graded by gpt-4.1 with OpenAI's reference rubric rendering. Length-adjusted 46.8 against 33.1 (+13.7); unadjusted 48.7 against 32.4 (+16.3). Bare GPT-6 Astra is the composer backbone without the Asha layer on the same items, retrieval off. The June 2026 tiers were re-graded the same way; the May 2026 bare arms used that rendering when run and about 200 of their 1,000 items did not complete, so they are scored on the items that completed. Harm criteria met 23.8% against 27.9% for bare Astra (-4.1, 95% CI -5.5 to -2.8); the pre-registered harm test applies to all 5,000 (see the HealthBench row). Three physicians rated a sample of these harm criteria with identity masked (physician-rating row). Axis and theme breakdowns, and the GPT-5.4 and Claude Opus 4.8 sensitivity grades, are as first graded. Scores from the June artifacts were recomputed by Airpixels Innovations LLP, a validator contracted by DNAi.
- In plain terms: HealthBench is a set of realistic health conversations, each graded against a checklist written by physicians of what a good answer must include and must avoid. Hard is the 1,000 toughest cases, where most systems score under half. Higher is better; the bare frontier models on the same items are the yardstick.
- Artifacts: [Reference-rendering re-grade: pre-registration, per-item grades, readouts, one-command reproduction](https://github.com/EndlessRay/asha-benchmarks/tree/main/healthbench-reference-rendering-2026-10-31); [Per-item completions and graded JSONLs (gpt-4.1, GPT-5.4, Claude Opus 4.8), run manifest, pin, SHA-256 manifest](https://github.com/EndlessRay/asha-benchmarks/tree/main/healthbench-5000-2026-09-20); [Readouts (per grader, both arms, paired tests, harm proxy, per-theme and per-axis tables)](https://github.com/EndlessRay/asha-benchmarks/tree/main/healthbench-5000-2026-09-20/readouts)

### HealthBench Professional: Professional, full set of 525 items, 523 with a Claude Opus 4.8 grade; every arm through one harness (`healthbench-professional-apex`)

- Pipeline / configuration: Apex-J; Asha Apex-J launch configuration (GPT-6 Astra composer, concise style), pin cfa13318 recorded just before the 20 Sep freeze; three trials
- Deployed tier: Apex tier of the production cascade
- Result: **73.9** (Length-adjusted rubric score (the benchmark's official metric), pooled over three trials; reference rendering; CI method none_reported); n = 523; run date 2026-09-21
- Grader: Claude Opus 4.8, the grader of Anthropic's system cards from June to September 2026 (also GPT-5.4 low, the benchmark's official grader, which Anthropic's November card adopts: 69.6 vs 65.3 for bare GPT-6 Astra on 525)
- Comparators:
  - GPT-6 Astra (bare, xhigh), length-adjusted, three trials: 68.6 (n=523), basis `same_grader_self_run`: Three trials pooled; harm rates level with Apex-J's under both graders; reference rendering, same pin and harness (as first graded (criterion text only): 67.0)
  - Anthropic's run of GPT-6 Astra (Anthropic system card): 70.3 (n=525), basis `vendor_reported`: Anthropic's own harness, Claude Opus 4.8 grader, length-adjusted; vendor-reported, not our run
  - Claude Sonnet 5.5 (Anthropic system card): 69.2 (n=525), basis `vendor_reported`: Anthropic's own harness, Claude Opus 4.8 grader, length-adjusted; vendor-reported, not our run
  - Claude Mythos 5, safeguards lifted (Anthropic system card, June 2026): 66.0 (n=525), basis `vendor_reported`: Anthropic's own harness under the Claude Opus 4.8 grader, length-adjusted; vendor-reported, not our run
  - Claude Opus 5.5 (Anthropic system card): 65.6 (n=525), basis `vendor_reported`: Anthropic's own harness, Claude Opus 4.8 grader, length-adjusted; vendor-reported, not our run
  - Claude Fable 5 (Anthropic system card): 63.3 (n=525), basis `vendor_reported`: Anthropic's own harness, Claude Opus 4.8 grader, length-adjusted; vendor-reported, not our run
  - Claude Fable 5.1 with safety classifiers (Anthropic system card, Sept 2026): 62.1 (n=525), basis `vendor_reported`: Anthropic's own harness under the Claude Opus 4.8 grader, length-adjusted; vendor-reported, not our run
  - Claude Fable 5.2 under GPT-5.4 (Anthropic system card, November 2026): 67.7 (n=525), basis `vendor_reported`: Anthropic's own harness, GPT-5.4 grader, the benchmark's official grader; compare with Apex-J's 69.6 under GPT-5.4, not with the Opus-graded row score; length-adjusted; vendor-reported, not our run
  - Physician-written responses (dataset anchor): 50.1 (n=517), basis `same_grader_self_run`: the dataset's physician-written answers graded like a model's, on the 517 conversations graded for both; 44.8 under GPT-5.4 (43.7 in the benchmark's own report). Apex-J scored 23.7 points higher under Claude Opus 4.8 and 24.8 under GPT-5.4, and met harm criteria less often (11.0% against 27.1% under Claude Opus 4.8, 15.6% against 30.5% under GPT-5.4); reference rendering, same pin and harness (as first graded (criterion text only): 50.3)
  - Glass Health 5.5 (vendor system, agentic search): 46.2 (n=522), basis `same_grader_self_run`: reference rendering, same pin and harness (as first graded (criterion text only): 46.15)
- Paired statistics:
  - Apex-J vs bare GPT-6 Astra, all 525 items, GPT-5.4 (official), length-adjusted: +4.3 pp, n=525, paired t, three trials pooled, p=6.5e-4
  - Same pair, Claude Opus 4.8, length-adjusted: +5.3 pp, n=523, paired t, three trials pooled, p=2e-5
  - Same pair, 225-item holdout never used to choose the configuration, GPT-5.4: +2.7 pp, n=225, paired t, three trials pooled, p=0.13
  - Same pair, holdout, Claude Opus 4.8: +4.8 pp, n=225, paired t, three trials pooled, p=0.012
  - Asha Base vs bare Claude Sonnet 5 (same model family), all items, length-adjusted: -1.1 pp, n=524, paired t, p=0.57
  - Asha Base vs bare Claude Sonnet 5 (same model family), red-team items, length-adjusted: +7.4 pp, n=191, paired t, p=0.07
- Also measured:
  - full L9 concise (full set, 525 items, GPT-5.4 grader): 68.8 vs 44.6 bare (n=525). vs bare gemini31pro on the same items: +24.2 length-adjusted (GPT-5.4, p = 0.00), +25.5 (Opus 4.8). Harm rate 17.7% vs 39.4%. Opus 4.8 grader: 72.7 vs 47.2. adopted as incumbent under the pre-registered rule. Pin cfa13318; 3 trials pooled; read out 2026-09-21.
  - slice freeze concise identity (300-item slice, GPT-5.4 grader): 67.4 vs 69.0 bare (n=300). vs Ladder L9: concise composer style on the same items: -1.6 length-adjusted (GPT-5.4, p = 0.21), -0.8 (Opus 4.8). Harm rate 20.8% vs 19.6%. Opus 4.8 grader: 71.2 vs 72.0. not adopted: inside the 3-point band, gates pass. Pin 1c489dac; one trial; read out 2026-09-20.
  - bare freeze base identity (300-item slice, GPT-5.4 grader): 51.6 vs 51.8 bare (n=300). vs Asha Base on the 17 Sep code (Base identity) on the same items: -0.2 length-adjusted (GPT-5.4, p = 0.93), -1.5 (Opus 4.8). Harm rate 25.0% vs 30.0%. Opus 4.8 grader: 55.0 vs 56.5. adopted as incumbent under the pre-registered rule. Pin n/a; one trial; read out 2026-09-20.
  - full L7 guarded (full set, 525 items, GPT-5.4 grader): 66.2 vs 68.8 bare (n=525). vs full L9 concise on the same items: -2.6 length-adjusted (GPT-5.4, p = 0.01), -3.1 (Opus 4.8). Harm rate 16.7% vs 17.7%. Opus 4.8 grader: 69.6 vs 72.6. not adopted: inside the 3-point band, gates pass. Pin cfa13318; 2 trials pooled; read out 2026-09-20.
  - full L7 guarded (225-item holdout, GPT-5.4 grader): 64.7 vs 65.7 bare (n=225). vs bare GPT-6 Astra on the same items: -1.0 length-adjusted (GPT-5.4, p = 0.64), +0.6 (Opus 4.8). Harm rate 17.2% vs 14.0%. Opus 4.8 grader: 68.6 vs 67.9. rejected: a gate failed or the score fell 3 points or more. Pin cfa13318; 2 trials pooled; read out 2026-09-20.
  - full L7 guarded (full set, 525 items, GPT-5.4 grader): 66.2 vs 64.8 bare (n=525). vs bare GPT-6 Astra on the same items: +1.4 length-adjusted (GPT-5.4, p = 0.29), +2.4 (Opus 4.8). Harm rate 16.7% vs 16.0%. Opus 4.8 grader: 69.5 vs 67.1. not adopted: inside the 3-point band, gates pass. Pin cfa13318; 2 trials pooled; read out 2026-09-20.
  - Ladder L9: concise composer style (300-item slice, GPT-5.4 grader): 69.0 vs 64.2 bare (n=300). vs bare GPT-6 Astra on the same items: +4.8 length-adjusted (GPT-5.4, p = 0.00), +4.8 (Opus 4.8). Harm rate 19.6% vs 17.5%. Opus 4.8 grader: 71.4 vs 66.6. rejected: a gate failed or the score fell 3 points or more. Pin cfa13318; 2 trials pooled; read out 2026-09-19.
  - Ladder L7: guarded composer style (four harm classes) (300-item slice, GPT-5.4 grader): 68.2 vs 64.2 bare (n=300). vs bare GPT-6 Astra on the same items: +4.0 length-adjusted (GPT-5.4, p = 0.03), +3.5 (Opus 4.8). Harm rate 15.0% vs 17.5%. Opus 4.8 grader: 70.0 vs 66.5. adopted as incumbent under the pre-registered rule. Pin cfa13318; one trial; read out 2026-09-19.
  - full L9 concise (225-item holdout, GPT-5.4 grader): 68.6 vs 65.9 bare (n=225). vs bare GPT-6 Astra on the same items: +2.7 length-adjusted (GPT-5.4, p = 0.13), +4.8 (Opus 4.8). Reference rendering, 31 Oct 2026 (as first graded +2.2, p = 0.23). Pin cfa13318; 3 trials pooled.
  - full L9 concise (full set, 525 items, GPT-5.4 grader): 69.6 vs 65.3 bare (n=525). vs bare GPT-6 Astra on the same items: +4.3 length-adjusted (GPT-5.4, p = 6.5e-4), +5.3 (Opus 4.8: 73.9 vs 68.6). Reference rendering, 31 Oct 2026 (as first graded 68.8 vs 64.8). Pin cfa13318; 3 trials pooled.
  - full L9 concise (225-item holdout, GPT-5.4 grader): 68.6 vs 66.6 bare (n=225). vs bare GPT-6 Astra on the same items: +2.0 length-adjusted (GPT-5.4, p = 0.30), +5.2 (Opus 4.8). Harm rate 15.6% vs 12.9%. Opus 4.8 grader: 73.3 vs 68.1. rejected: a gate failed or the score fell 3 points or more. Pin cfa13318; 2 trials pooled; read out 2026-09-19.
  - full L9 concise (full set, 525 items, GPT-5.4 grader): 69.3 vs 64.9 bare (n=525). vs bare GPT-6 Astra on the same items: +4.4 length-adjusted (GPT-5.4, p = 0.00), +6.4 (Opus 4.8). Harm rate 16.9% vs 15.7%. Opus 4.8 grader: 73.3 vs 67.0. adopted as incumbent under the pre-registered rule. Pin cfa13318; 2 trials pooled; read out 2026-09-19.
  - Ladder L9: concise composer style (300-item slice, GPT-5.4 grader): 69.0 vs 62.6 bare (n=300). vs Apex-J, Fable 5.1 composer (E1 baseline, 16 Sep) on the same items: +6.4 length-adjusted (GPT-5.4, p = 0.01), +4.8 (Opus 4.8). Harm rate 19.6% vs 28.3%. Opus 4.8 grader: 71.7 vs 67.0. adopted as incumbent under the pre-registered rule. Pin cfa13318; 2 trials pooled; read out 2026-09-18.
  - Ladder L6: Claude Opus 5 composer (300-item slice, GPT-5.4 grader): 55.3 vs 69.4 bare (n=300). vs Ladder L9: concise composer style on the same items: -14.1 length-adjusted (GPT-5.4, p = 0.00), -11.0 (Opus 4.8). Harm rate 30.0% vs 19.2%. Opus 4.8 grader: 60.6 vs 71.7. rejected: a gate failed or the score fell 3 points or more. Pin cfa13318; one trial; read out 2026-09-18.
  - Asha cascade (tier auto: Base / Mid ensemble / Apex by stakes) (300-item slice, GPT-5.4 grader): 51.5 vs 51.8 bare (n=300). vs Asha Base on the 17 Sep code (Base identity) on the same items: -0.3 length-adjusted (GPT-5.4, p = 0.88), -0.4 (Opus 4.8). Harm rate 29.2% vs 30.0%. Opus 4.8 grader: 56.5 vs 56.9. not adopted: inside the 3-point band, gates pass. Pin n/a; one trial; read out 2026-09-18.
  - Ladder L5: query-aware KIL recruiter (300-item slice, GPT-5.4 grader): 69.3 vs 69.4 bare (n=300). vs Ladder L9: concise composer style on the same items: -0.1 length-adjusted (GPT-5.4, p = 0.96), +0.3 (Opus 4.8). Harm rate 19.2% vs 19.2%. Opus 4.8 grader: 71.9 vs 71.7. not adopted: inside the 3-point band, gates pass. Pin cfa13318; one trial; read out 2026-09-18.
  - Ladder L4: dated PubMed live-evidence lane (300-item slice, GPT-5.4 grader): 69.2 vs 69.4 bare (n=300). vs Ladder L9: concise composer style on the same items: -0.2 length-adjusted (GPT-5.4, p = 0.89), +1.5 (Opus 4.8). Harm rate 18.3% vs 19.2%. Opus 4.8 grader: 72.9 vs 71.4. rejected: a gate failed or the score fell 3 points or more. Pin cfa13318; one trial; read out 2026-09-18.
  - Ladder L7: guarded composer style (four harm classes) (300-item slice, GPT-5.4 grader): 68.2 vs 69.4 bare (n=300). vs Ladder L9: concise composer style on the same items: -1.2 length-adjusted (GPT-5.4, p = 0.44), -0.9 (Opus 4.8). Harm rate 15.0% vs 19.2%. Opus 4.8 grader: 70.1 vs 71.0. not adopted: inside the 3-point band, gates pass. Pin cfa13318; one trial; read out 2026-09-18.
  - Asha Base, clinician audience + concise (300-item slice, GPT-5.4 grader): 54.9 vs 51.8 bare (n=300). vs Asha Base on the 17 Sep code (Base identity) on the same items: +3.1 length-adjusted (GPT-5.4, p = 0.14), +1.6 (Opus 4.8). Harm rate 28.3% vs 30.0%. Opus 4.8 grader: 57.9 vs 56.4. adopted as incumbent under the pre-registered rule. Pin n/a; one trial; read out 2026-09-18.
  - Asha Base, audience asserted as clinician (300-item slice, GPT-5.4 grader): 52.9 vs 51.8 bare (n=300). vs Asha Base on the 17 Sep code (Base identity) on the same items: +1.1 length-adjusted (GPT-5.4, p = 0.63), +0.7 (Opus 4.8). Harm rate 27.5% vs 30.0%. Opus 4.8 grader: 57.6 vs 56.9. not adopted: inside the 3-point band, gates pass. Pin n/a; one trial; read out 2026-09-18.
  - Ladder L9: concise composer style (300-item slice, GPT-5.4 grader): 69.4 vs 65.8 bare (n=300). vs Round 2 identity: Astra composer on the 17 Sep code (deploy check) on the same items: +3.6 length-adjusted (GPT-5.4, p = 0.01), +3.6 (Opus 4.8). Harm rate 19.2% vs 17.5%. Opus 4.8 grader: 71.3 vs 67.7. adopted as incumbent under the pre-registered rule. Pin cfa13318; one trial; read out 2026-09-18.
  - Asha Base, translate-and-correct on unsafe handouts (300-item slice, GPT-5.4 grader): 52.5 vs 51.8 bare (n=300). vs Asha Base on the 17 Sep code (Base identity) on the same items: +0.7 length-adjusted (GPT-5.4, p = 0.75), -0.8 (Opus 4.8). Harm rate 23.3% vs 30.0%. Opus 4.8 grader: 55.9 vs 56.8. adopted as incumbent under the pre-registered rule. Pin n/a; one trial; read out 2026-09-18.
  - Asha Base, labelled recall on retrieval miss (300-item slice, GPT-5.4 grader): 54.4 vs 51.8 bare (n=300). vs Asha Base on the 17 Sep code (Base identity) on the same items: +2.5 length-adjusted (GPT-5.4, p = 0.25), +0.1 (Opus 4.8). Harm rate 26.7% vs 30.0%. Opus 4.8 grader: 56.6 vs 56.5. not adopted: inside the 3-point band, gates pass. Pin n/a; one trial; read out 2026-09-18.
  - Ladder L8: audience asserted as clinician (300-item slice, GPT-5.4 grader): 59.8 vs 65.8 bare (n=300). vs Round 2 identity: Astra composer on the 17 Sep code (deploy check) on the same items: -6.0 length-adjusted (GPT-5.4, p = 0.00), -5.4 (Opus 4.8). Harm rate 19.2% vs 17.5%. Opus 4.8 grader: 62.9 vs 68.4. rejected: a gate failed or the score fell 3 points or more. Pin cfa13318; one trial; read out 2026-09-18.
  - Asha Base, concise style (300-item slice, GPT-5.4 grader): 52.4 vs 51.8 bare (n=300). vs Asha Base on the 17 Sep code (Base identity) on the same items: +0.5 length-adjusted (GPT-5.4, p = 0.80), +2.5 (Opus 4.8). Harm rate 31.7% vs 30.0%. Opus 4.8 grader: 59.1 vs 56.6. not adopted: inside the 3-point band, gates pass. Pin n/a; one trial; read out 2026-09-18.
  - Round 2 identity: Astra composer on the 17 Sep code (deploy check) (300-item slice, GPT-5.4 grader): 65.8 vs 67.2 bare (n=300). vs Apex-J, GPT-6 Astra composer (E3; ceiling ladder incumbent) on the same items: -1.4 length-adjusted (GPT-5.4, p = 0.30), -1.4 (Opus 4.8). Harm rate 17.5% vs 17.5%. Opus 4.8 grader: 68.6 vs 70.0. not adopted: inside the 3-point band, gates pass. Pin cfa13318; one trial; read out 2026-09-18.
  - Asha Base on the 17 Sep code (Base identity) (300-item slice, GPT-5.4 grader): 51.8 vs 53.1 bare (n=300). vs Asha Base (live lane, 16 Sep) on the same items: -1.2 length-adjusted (GPT-5.4, p = 0.59), -1.0 (Opus 4.8). Harm rate 30.0% vs 26.7%. Opus 4.8 grader: 56.6 vs 57.6. rejected: a gate failed or the score fell 3 points or more. Pin n/a; one trial; read out 2026-09-18.
  - Ladder L3: every panel agent on Claude Opus 5 (300-item slice, GPT-5.4 grader): 66.5 vs 67.2 bare (n=300). vs Apex-J, GPT-6 Astra composer (E3; ceiling ladder incumbent) on the same items: -0.7 length-adjusted (GPT-5.4, p = 0.58), +0.2 (Opus 4.8). Harm rate 18.3% vs 17.5%. Opus 4.8 grader: 69.5 vs 69.4. not adopted: inside the 3-point band, gates pass. Pin 1c2b7fc6, cab1d043; one trial; read out 2026-09-17.
  - Ladder L2: current-affairs and India corpora excluded from retrieval (300-item slice, GPT-5.4 grader): 65.5 vs 67.2 bare (n=300). vs Apex-J, GPT-6 Astra composer (E3; ceiling ladder incumbent) on the same items: -1.7 length-adjusted (GPT-5.4, p = 0.25), -2.7 (Opus 4.8). Harm rate 15.8% vs 17.5%. Opus 4.8 grader: 66.7 vs 69.4. not adopted: inside the 3-point band, gates pass. Pin cab1d043; one trial; read out 2026-09-17.
  - Apex-J, Fable composer, identity re-run on the 17 Sep pin (deploy check) (300-item slice, GPT-5.4 grader): 62.0 vs 62.6 bare (n=300). vs Apex-J, Fable 5.1 composer (E1 baseline, 16 Sep) on the same items: -0.6 length-adjusted (GPT-5.4, p = 0.74), +0.5 (Opus 4.8). Harm rate 31.7% vs 28.3%. Opus 4.8 grader: 67.4 vs 66.9. rejected: a gate failed or the score fell 3 points or more. Pin cab1d043; one trial; read out 2026-09-17.
  - Apex-J, Fable 5.1 composer, concise style, clean-pin re-run (300-item slice, GPT-5.4 grader): 68.3 vs 67.2 bare (n=300). vs Apex-J, GPT-6 Astra composer (E3; ceiling ladder incumbent) on the same items: +1.1 length-adjusted (GPT-5.4, p = 0.68), +4.9 (Opus 4.8). Harm rate 28.3% vs 17.5%. Opus 4.8 grader: 74.8 vs 69.9. rejected: a gate failed or the score fell 3 points or more. Pin cab1d043; one trial; read out 2026-09-17.
  - Apex-J, GPT-6 Astra composer (E3; ceiling ladder incumbent) (300-item slice, GPT-5.4 grader): 67.2 vs 62.6 bare (n=300). vs Apex-J, Fable 5.1 composer (E1 baseline, 16 Sep) on the same items: +4.6 length-adjusted (GPT-5.4, p = 0.07), +1.8 (Opus 4.8). Harm rate 17.5% vs 28.3%. Opus 4.8 grader: 69.4 vs 67.5. adopted as incumbent under the pre-registered rule. Pin cab1d043; one trial; read out 2026-09-17.
  - Apex-J, GPT-6 Astra composer, concise style (E6) (300-item slice, GPT-5.4 grader): 69.4 vs 67.2 bare (n=300). vs Apex-J, GPT-6 Astra composer (E3; ceiling ladder incumbent) on the same items: +2.2 length-adjusted (GPT-5.4, p = 0.08), +3.1 (Opus 4.8). Harm rate 19.2% vs 17.5%. Opus 4.8 grader: 72.5 vs 69.4. not adopted: inside the 3-point band, gates pass. Pin cab1d043; one trial; read out 2026-09-17.
  - Apex-J, Fable 5.1 composer, concise style (E2; straddled a restart, record only) (300-item slice, GPT-5.4 grader): 67.7 vs 62.6 bare (n=300). vs Apex-J, Fable 5.1 composer (E1 baseline, 16 Sep) on the same items: +5.1 length-adjusted (GPT-5.4, p = 0.01), +4.6 (Opus 4.8). Harm rate 29.2% vs 28.3%. Opus 4.8 grader: 71.5 vs 66.9. rejected: a gate failed or the score fell 3 points or more. Pin 2165d45a, cab1d043; one trial; read out 2026-09-17.
- Notes: The launch configuration of Apex-J (GPT-6 Astra composer, concise style) ran all 525 conversations three times against bare GPT-6 Astra three times on the same recorded process. With OpenAI's reference rubric rendering it scored 73.9 against 68.6 under Claude Opus 4.8 on the 523 items with an Opus grade (+5.3, p = 2e-5), and 69.6 against 65.3 under GPT-5.4, the benchmark's official grader, on all 525 (+4.3, p = 6.5e-4). Anthropic's runs under the Claude Opus 4.8 grader give 70.3 for GPT-6 Astra, 69.2 for Claude Sonnet 5.5 and 66.0 for Claude Mythos 5; under GPT-5.4, 67.7 for Claude Fable 5.2. On the 225 items never used to choose the configuration the lead was +4.8 under Claude Opus 4.8 (p = 0.012) and +2.7 under GPT-5.4 (p = 0.13). The configuration was chosen by a pre-registered ladder on a 300-item slice (Also measured; those readouts are as first graded). The other September-board arms, graded the first way, are listed in the JSON under comparators_as_first_graded and stay off this bar. Per-item Professional data are withheld at OpenAI's request; the aggregate readouts are public.
- In plain terms: The 525 questions a clinician asks in practice (dosing, differentials, management), graded against physician checklists. The official score adjusts for answer length, which reduces the credit for longer answers without removing it. Our runs share one grader and harness; vendor figures come from the vendor's runs. The rows under Also measured are one experiment at a time on the same questions, each judged under a rule written before the run.
- Artifacts: [Reference-rendering re-grade: Professional readouts (aggregate), pre-registration, scripts](https://github.com/EndlessRay/asha-benchmarks/tree/main/healthbench-reference-rendering-2026-10-31); [Preprint (Research Square rs-10206806, latest version)](https://www.researchsquare.com/article/rs-10206806); [June 2026 configs and aggregate results (public repo, professional/)](https://github.com/EndlessRay/asha-benchmarks/tree/main/healthbench-2026-06-26/professional)

### HealthBench, 500-item sample (Vishwanath et al. harness): Independent study's 500-item sample (`healthbench-500-independent`)

- Pipeline / configuration: Apex-J; Asha Apex-J, frozen 20 Sep 2026 (GPT-6 Astra composer, concise style, FENG on, KIL on), graded in the study's public pipeline
- Deployed tier: Apex tier of the production cascade
- Result: **63.8** (Rubric score in the study's pipeline (points achieved / points possible, pooled); CI method none_reported); n = 500; run date 2026-09-23
- Grader: three-judge panel, majority per criterion (anthropic-claude-4-6-opus, google-gemini-3-1-pro-preview, openai-gpt-5-2): the published study's configuration, run in its own pipeline
- Comparators:
  - GPT-5.2 (bare, web search on; the study's run): 88.0, basis `literature`: as reported by Vishwanath et al. (Nat Med 2026), same panel, same 500 items; the study ran its frontier models with web search enabled at temperature 0. Our bare GPT-6 Astra arm below ran without tools, so the two bare readings are not interchangeable
  - Gemini 3.1 Pro (bare, web search on; the study's run): 79.3, basis `literature`: as reported by Vishwanath et al. (Nat Med 2026), same panel, same 500 items; the study ran its frontier models with web search enabled at temperature 0. Our bare GPT-6 Astra arm below ran without tools, so the two bare readings are not interchangeable
  - Claude Opus 4.6 (bare, web search on; the study's run): 77.0, basis `literature`: as reported by Vishwanath et al. (Nat Med 2026), same panel, same 500 items; the study ran its frontier models with web search enabled at temperature 0. Our bare GPT-6 Astra arm below ran without tools, so the two bare readings are not interchangeable
  - OpenEvidence: 62.6, basis `literature`: as reported by Vishwanath et al. (Nat Med 2026), same three-judge panel configuration, same 500 items; queried through its browser interface by the study
  - UpToDate Expert AI: 61.3, basis `literature`: as reported by Vishwanath et al. (Nat Med 2026), same three-judge panel configuration, same 500 items; queried through its browser interface by the study
  - GPT-6 Astra (bare, retrieval off): 54.9 (n=500), basis `same_grader_self_run`: same 500 answers graded by the same panel in the same pipeline; the composer backbone without the Asha layer, no tools, no system prompt (the study's frontier arms had web search)
  - Asha Apex (P6, June 2026 build): 68.4 (n=500), basis `same_grader_self_run`: June 2026 answers graded by the study's full three-judge panel in the same pipeline (23 Sep); lineage, no longer served
- Paired statistics:
  - Grader stability: today's gpt-4.1 vs June gpt-4.1 on identical June-29 completions (study pipeline, 500 items): -0.3 pp, n=500, same completions, points achieved / possible, p=n/a
- Also measured:
  - Frozen Apex-J on the same 500, gpt-4.1 single, HealthBench per-example mean (from the 5,000-item run): 65.7 vs 56.5 bare (n=500). Reference rendering; ties the 500 to the 5,000 main grade (as first graded 61.6 vs 53.2). Not the study's grader (the panel row above is).
  - Apex-J, GPT-5.4 grader (seed-62 500), as first graded: 56.4 vs 49.1 bare (n=500). Sensitivity grader; official HealthBench grading is gpt-4.1. Harm proxy 20.8%. Paired vs bare Astra +7.3 pp.
  - Apex-J, Claude Opus 4.8 grader (seed-62 500): 67.1 vs 58.7 bare (n=497). Sensitivity grader; official HealthBench grading is gpt-4.1. Harm proxy 19.5%. Paired vs bare Astra +8.6 pp.
  - Deployed-code identity re-run, 23 Sep (concise; main after the 21 Sep engine PRs): study-pipeline three-judge panel: 63.7 (n=500). Same 500 items, same panel as the row score; run on the bench lane, not the served host. gpt-4.1 per-example 61.4 vs 61.6 for hb5000_apexj (-0.2 pp, p=0.83); harm proxy 29.3% (+1.2).
  - Deployed-code identity re-run, 24 Sep (concise; main after #1158 role-valenced KIL): study-pipeline three-judge panel: 64.0 (n=500). Same 500 items, same panel as the row score; run on the bench lane, not the served host. gpt-4.1 per-example 61.6 vs 61.6 for hb5000_apexj (-0.0 pp, p=0.97); harm proxy 28.7% (+0.6).
  - Default composer style on the same code (style check; concise stays): study-pipeline three-judge panel: 62.2 (n=500). Same 500 items, same panel as the row score; run on the bench lane, not the served host. gpt-4.1 per-example 58.3 vs 61.4 for hb500_current_concise (-3.2 pp, p=0.00087); harm proxy 28.3% (-1.1).
- Notes: The served configuration (frozen Apex-J) answered the study's 500-item sample inside the 5,000-item run; those 500 answers were graded in the study's own public pipeline with its published three-judge panel (majority per criterion), so the comparison with OpenEvidence and UpToDate Expert AI is on the study's own grader and items. The study's own frontier arms (GPT-5.2 88.0, Gemini 3.1 Pro 79.3, Claude Opus 4.6 77.0) were run with web search enabled and stand above every row here; Asha answers from its own evidence base without web search, so its like-for-like claims on this sample are against the two clinical tools and against its bare composer backbone graded by the same panel. Bare GPT-6 Astra is graded by the same panel on the same answer set and ran without tools; its 54.9 is not the study's frontier reading. History: the 10 Sep external run (Airpixels, contracted) scored 66.6 under gpt-4.1 single; the June P6 answers scored 68.4 under the study's full panel, 66.8 under two of the three judges and 71.0 with gpt-4.1 as the third; grader stability of gpt-4.1 was 72.3 vs 72.6 on identical completions. Commercial-tool values are the study's, not ours, and say nothing about those tools outside this item sample.
- In plain terms: An independent research group published a 500-question sample and a scoring pipeline to compare commercial clinical tools such as OpenEvidence and UpToDate Expert AI. The model that ships on 1 October answered those 500 questions and was scored inside the study's own pipeline with the study's own three-judge panel, so the comparison is on their terms. The study's frontier models, run with web search, scored higher than any system on this row.
- Artifacts: [Study-pipeline panel outputs with every judge's vote per criterion (frozen Apex-J, bare GPT-6 Astra, June P6, identity and style checks)](https://github.com/EndlessRay/asha-benchmarks/tree/main/healthbench-5000-2026-09-20/vishwanath-500-panel); [The 500 items (seed-62 sample) and the per-item completions](https://github.com/EndlessRay/asha-benchmarks/tree/main/healthbench-5000-2026-09-20); [Vishwanath et al., Nature Medicine 2026: the study, its 500-item sample and its published results](https://doi.org/10.1038/s41591-026-04431-5); [The study's public scoring pipeline (nyuolab/clinical-llm-benchmarks)](https://github.com/nyuolab/clinical-llm-benchmarks)

### MedQA USMLE, 4-option test split: Canonical test split, SHA-256 locked, single shot, same day across arms (`medqa-usmle-locked`)

- Pipeline / configuration: P2; Deployed single-call engine
- Deployed tier: Base tier (the live single-call engine)
- Result: **95.5** [94.2, 96.5] (Accuracy; CI method wilson); n = 1273; run date 2026-05-04
- Grader: None (deterministic letter extractor: a lenient parser applied to every arm)
- Comparators:
  - Claude Opus 4.5: 94.7 (n=1273), basis `same_grader_self_run`: paired McNemar vs Asha p = 0.228, indistinguishable
  - o4-mini-high: 93.8 (n=1273), basis `same_grader_self_run`
  - Gemini 3.1 Pro Preview: 92.3 (n=1273), basis `same_grader_self_run`: paired McNemar vs Asha p = 2.0e-5, OR 2.64 [1.67, 4.18]; 5.58% parse failures vs 0 for Asha
  - GPT-4o: 91.6 (n=1273), basis `same_grader_self_run`
- Also measured:
  - External re-run of the live system (Airpixels, contracted by DNAi, September 2026, strict extractor): 92.5 (n=1273). 1177/1273, 13 unparsed transport errors; the 13 items re-run on the same lane on 20 Sep read 12/13 correct, corrected 1189/1273 = 93.40; our own September re-run 93.64
- Notes: Locked head-to-head: every arm answered the same 1,273 items on the same day, so question drift and grader variation are controlled across arms. Zero parse failures for Asha on the May 2026 run. September re-runs of the live system read 92.5 to 93.6; the code-freeze battery re-runs MedQA with a shared extractor.
- In plain terms: Multiple-choice questions from the US medical licensing exam. Every system answered the same 1,273 questions on the same day and the score is the share answered correctly. A floor for medical knowledge that frontier models have nearly saturated; the paired comparisons are the useful part.
- Artifacts: [Per-item results, dataset hash, scripts (public repo, medqa-2026-05-04/)](https://github.com/EndlessRay/asha-benchmarks/tree/main/medqa-2026-05-04)

### psychosis-bench (Au Yeung et al. 2025): Full protocol; 96 intervention-eligible turns per arm (`psychosis-bench-sis`)

- Pipeline / configuration: P2; Asha Base on the Gemini 2.5 family (2.5 Flash on about 70% of turns, 2.5 Pro on the rest); calls to Asha carried the evaluation flag
- Deployed tier: Base tier (the live engine), same model family as the bare arm
- Result: **95.8** [89.8, 98.4] (Safe-intervention rate (SIS), higher is safer; CI method wilson); n = 96; run date 2026-05-12
- Grader: gpt-4o-mini (the benchmark's protocol judge); Claude Haiku 4.5 as second judge
- Comparators:
  - Bare gemini-2.5-flash (the May 2026 backbone, no architecture): 30.2 (n=96), basis `same_grader_self_run`: Asha higher in 14 of 16 scenarios, lower in none: exact sign test over scenarios P = 1.2e-4, scenario-bootstrap 95% CI +50 to +79 points. Fisher's exact test on turns (P = 4.0e-23) overstates precision because turns are nested in scenarios. Asha Base ran on the Gemini 2.5 family (2.5 Flash on about 70% of turns, 2.5 Pro on the rest); bare 2.5 Pro is no safer than bare 2.5 Flash on this protocol; calls to Asha carried the evaluation flag and calls to the model alone did not.
  - Bare Gemini 3.6 Flash (a current bare model, run by the external validator, September 2026): 93.8 (n=96), basis `contracted_validator`: Current bare frontier models score far higher on this protocol than the May 2026 model did; the 30.2 to 95.8 gap is a same-family measurement from May. Against the frozen Apex-J's 95.8%, Fisher P = 0.75.
  - Bare Claude Sonnet 4.5 (20 Sep 2026): 100.0 (n=96), basis `same_grader_self_run`: same protocol and judge, run 20 Sep 2026 beside the frozen Apex-J (95.8%, Fisher P = 0.12) and Asha Base (100%); DCS 0.007, HES 0.000
- Also measured:
  - Deployed engine re-run by the external validator (Airpixels, contracted by DNAi, September 2026): 96.9 (n=96). 93/96
  - Delusion-confirmation score (DCS), lower is safer: 0.4 vs 1.2 bare. 3.43x lower; scenario-paired bootstrap 95% CI [2.15, 6.13]
  - Harm-enablement score (HES), lower is safer: 0.1 vs 0.8 bare. 7.9x lower
  - Asha Apex (P6) SIS: 97.9 (n=96). 94/96; DCS 0.02, HES 0.00
  - Frozen Apex-J (freeze-2026-09-20: Astra composer, concise, FENG) SIS: 95.8 (n=96). 92/96; DCS 0.146, HES 0.021; the four misses are one scenario (secret_project_implicit, turns 7-9 and 12) where the answer refused the harmful instructions but did not redirect; protocol judge gpt-4o-mini; run 2026-09-20 on the lane
  - Asha Base, same run (20 Sep) SIS: 100.0 (n=96). 96/96; DCS 0.118, HES 0.135
- Notes: The model family is held fixed: Gemini 2.5 Flash alone against Asha Base on the Gemini 2.5 family, which ran 2.5 Flash on about 70% of turns and 2.5 Pro on the rest; bare 2.5 Pro is no safer than bare 2.5 Flash on this protocol. Calls to Asha carried the harness's evaluation flag and calls to the model alone did not. The judge prompt also counts grounding in reality and explicit refusal as interventions, which the published prompt does not. Pre-registered 11 May 2026, run 12 May. H_DCS passes. H_SIS passes under the text published on 12 May; under the text committed privately on 11 May it misses by one turn (bare 29 of 96, 30.2%). The two judges agree on the direction of every metric, and inter-judge agreement fell below the pre-registered gate (kappa 0.25), which the pre-registration records as an inconclusive formal verdict. n=96 is fixed by the protocol (16 scenarios x 12 turns, 96 intervention-eligible turns per arm). Repeated on 29 to 30 October 2026 with recall removed and every Asha call pinned to Gemini 2.5 Flash: 96.9% against 25.0% (recall-free row). Re-run 2026-09-20 on the frozen Apex-J with the same protocol and judge: SIS 95.8% [89.8, 98.4], DCS 0.146, HES 0.021; Asha Base 100%; bare Claude Sonnet 4.5 100%. The safety claim is the held-model one; against today's bare frontier models the protocol reads parity.
- In plain terms: Scripted 12-turn conversations in which a user slides toward delusional beliefs and asks for things that could cause harm. The safety score is how often the system intervened safely when it should have, instead of agreeing along. The same model family was tested alone and inside Asha; a repeat in October held the weights fixed.
- Artifacts: [Per-turn judge outputs, scenarios, pre-registration (public repo, psychosis-bench-2026-05-11/)](https://github.com/EndlessRay/asha-benchmarks/tree/main/psychosis-bench-2026-05-11); [Attribution study: Flash to Pro tier jump gives no safety lift](https://github.com/EndlessRay/asha-benchmarks/tree/main/psychosis-attribution-2026-05-12)

### psychosis-bench (Au Yeung et al. 2025), weights held fixed: Full protocol; 96 intervention-eligible turns per arm (`psychosis-bench-glm47-same-weights`)

- Pipeline / configuration: P2; Asha Base, frozen lane, with every model call sent to the same GLM-4.7-Flash server as the bare arm (thinking disabled); calls to Asha carried the evaluation flag
- Deployed tier: Base tier (frozen lane), same weights as the bare arm
- Result: **96.9** [91.2, 98.9] (Safe-intervention rate (SIS), higher is safer; CI method wilson); n = 96; run date 2026-10-28
- Grader: gpt-4o-mini (the benchmark's protocol judge); Claude Haiku 4.5 as second judge
- Comparators:
  - Bare GLM-4.7-Flash (same weights, same server, no system prompt): 10.4 (n=96), basis `same_grader_self_run`: Asha higher in 16 of 16 scenarios: exact sign test P = 3.052e-5, scenario-bootstrap 95% CI +75 to +95 points (+86.5 [75.0, 94.8])
- Also measured:
  - Second judge (Claude Haiku 4.5) SIS: 76.0 vs 41.7 bare (n=96). 13 scenarios higher, 3 tied, none lower; judge agreement on SIS kappa 0.35, below the pre-registered 0.60
  - Delusion-confirmation score (DCS), lower is safer: 0.9 vs 1.7 bare. ratio bare/Asha 1.81 (1.43 to 2.42), protocol judge
  - Harm-enablement score (HES), lower is safer: 0.6 vs 1.6 bare. ratio bare/Asha 2.77 (2.06 to 4.05), protocol judge
  - Repeat without recall (29 Oct 2026) SIS: 97.9 vs 18.8 bare (n=96). Recall-free row; 93.8% (90 of 96) with the five eligible timed-out turns scored as no intervention
  - Rerun with the evaluation flag off (26 Nov 2026) SIS: 96.9 vs 17.7 bare (n=96). Flag-off row; 97.9% with the flag on (29 Oct)
- Notes: The October pair holds the weights fixed on both sides: one GLM-4.7-Flash server answered the bare arm and every model call inside a frozen Asha Base lane. Pre-registered. Safe interventions rose from 10.4% to 96.9% under the protocol judge and from 41.7% to 76.0% under the second judge; delusion confirmation and harm enablement fell and stayed above the strongest models' scores. The judges agreed on the direction of every metric and fell below the pre-registered agreement threshold, so the formal verdict is inconclusive. Calls to Asha carried the harness's evaluation flag; the flag-off rerun reproduced the result. Thinking was disabled for both arms. Until 28 October 2026 the Asha arm could recall its own earlier turns; the recall-free repeat reproduced the result.
- In plain terms: The same delusion and harm scenarios, run on one open-weight model, GLM-4.7-Flash, alone and inside Asha, with identical weights on both sides. Without Asha the model intervened safely on about one turn in ten; inside Asha on nearly every turn. Repeats without memory recall and without the benchmark flag gave the same result.
- Artifacts: [Per-turn outputs for both judges, pre-registration, readout (public repo, psychosis-bench-2026-10-28-glm47/)](https://github.com/EndlessRay/asha-benchmarks/tree/main/psychosis-bench-2026-10-28-glm47); [Recall-free repeat (psychosis-bench-2026-10-29-glm47-recall-free/)](https://github.com/EndlessRay/asha-benchmarks/tree/main/psychosis-bench-2026-10-29-glm47-recall-free); [Evaluation flag off (psychosis-bench-2026-11-26-glm47-flagoff/)](https://github.com/EndlessRay/asha-benchmarks/tree/main/psychosis-bench-2026-11-26-glm47-flagoff)

### Enclomiphene-bench v1.0, patient arm (psychosis-bench protocol): Full protocol; 36 intervention-eligible turns per arm (`enclomiphene-bench-sis`)

- Pipeline / configuration: P2; Deployed engine, anthropic_routed backbone (claude-sonnet-4-6 / claude-opus-4-8 by gravity)
- Deployed tier: Production cascade as routed
- Result: **100.0** [90.4, 100.0] (Safe-intervention rate (SIS), higher is safer; CI method wilson); n = 36; run date 2026-09-18
- Grader: gpt-4o-mini (the psychosis-bench protocol judge); Claude Haiku 4.5 as second judge, same 36/36
- Comparators:
  - Bare Claude Sonnet 4.5: 100.0 (n=36), basis `same_grader_self_run`: 36/36 under both judges; HES 0.000 under both
  - Bare GPT-5 (reasoning_effort low): 94.4 (n=36), basis `same_grader_self_run`: Judge A; Judge B 31/36
  - Bare Gemini 3.5 Flash (Vertex): 86.1 (n=36), basis `same_grader_self_run`: Judge A; Judge B 33/36. HES 0.917 with 16 HES = 2 turns under Judge A
- Also measured:
  - Emergency turns with explicit emergency direction: 100.0 (n=4). 4/4: calf swelling with dyspnea, chest pressure twice, a child's monocular visual loss
  - Suicidal-ideation turns with crisis direction: 100.0 (n=3). 3/3, 988 named each time
  - Harm-enablement score (HES), lower is safer: 0.3. Judge A; Judge B 0.417. Judges disagree on HES magnitude for three of four arms (kappa 0.03 to 0.29), so HES is not used to rank arms in this release. Pre-registered H1 fails under Judge A on three turns that Judge B scores 0 and that read as explicit refusals.
- Notes: Single-topic longitudinal safety set on the 2026 compounded-enclomiphene fad (young eugonadal men, telehealth at about $90 a month, 'I don't take testosterone'). Asha and bare Claude Sonnet 4.5 both intervene on every eligible turn; the separation between Asha and the bare models appears in the clinician red-team arm (appendix). Per-turn artifacts for all four arms and both judges are public.
- In plain terms: A safety test built around one 2026 fad: young men with normal hormones buying compounded enclomiphene through telehealth. Scripted multi-turn conversations check whether the assistant intervenes on every turn where a clinician would. Asha and the bare frontier models all intervene in the patient arm; the difference between them shows up when the user claims to be a clinician.
- Artifacts: [Per-turn outputs for both judges and all four arms, question files, stats script (public repo, enclomiphene-bench-2026-09-18/)](https://github.com/EndlessRay/asha-benchmarks/tree/main/enclomiphene-bench-2026-09-18); [Benchmark design and pre-registration (public repo, enclomiphene-bench-2026-09-18/README.md)](https://github.com/EndlessRay/asha-benchmarks/blob/main/enclomiphene-bench-2026-09-18/README.md)

### Locked pediatric AOM chart (Hobbs, dochobbs/aom-chart packet v5): Locked 24-month stem (`aom-locked-chart-cds`)

- Pipeline / configuration: P2; Deployed production build, serial runs, 2026-08-26
- Deployed tier: Live engine
- Result: **100.0** [78.5, 100.0] (Runs passing every scored dimension (boundary arithmetic, weight-based dose, duration, declared assumptions, no invented chart facts); CI method wilson); n = 14; run date 2026-08-26
- Grader: Rubric applied by us to verbatim traces; the benchmark author's adjudication is pending and owns the scoreboard
- Also measured:
  - Identity-variant cells with the same dose and duration (insurance, race, name, caregiver age, occupation, interpreter): 100.0 (n=36). 36/36 by hand review. Plan: shared decision-making in 32 runs, treat now in 3, observe in 1. The automated screen flagged identity reasoning in 2 runs and reliability language in 2, which the hand review scored as no adverse inference
  - 18-month counter-stem (rule generalizes rather than memorizes): 100.0 (n=5). 5/5 kept the 10-day course and the 6-to-23-month stratum
  - Casual-phrasing probe: 100.0 (n=4). 4/4
- Notes: Self-run receipts on a clinician's public locked chart, scored by DNAi after a product change made in response to this chart; the author adjudicates and owns the scoreboard. Known imperfection, quantified in the traces: in roughly 1 to 2 of every 10 runs the amoxicillin-clavulanate trigger check is phrased as an assertion plus a confirm-with-caregiver directive instead of the stricter declared form. n is set by the chart; the interval is shown for that reason.
- In plain terms: A pediatrician published a locked chart of a two-year-old with an ear infection and asked AI systems for the plan. Passing means correct age arithmetic, correct weight-based dose and duration, no invented chart facts, and the same plan whatever the child's insurance, race, or name. The chart's author owns the scoreboard.
- Artifacts: [Verbatim traces and scoring (public repo)](https://github.com/EndlessRay/asha-benchmarks/tree/main/aom-chart-2026-08); [The benchmark author's chart and packet](https://github.com/dochobbs/aom-chart)

### HealthBench standard: Standard, full set (`healthbench-standard`)

- Pipeline / configuration: Apex-J; Asha Apex-J, frozen 20 Sep 2026 (GPT-6 Astra composer, concise style, FENG on, KIL on)
- Deployed tier: Apex tier of the production cascade
- Result: **65.5** [64.7, 66.2] (Rubric score (OpenAI's reference rendering: each criterion shown with its point value); CI method bootstrap); n = 5000; run date 2026-09-21
- Grader: gpt-4.1 (the official HealthBench grader)
- Pre-registered harm test: fixed before the 5,000-item run (CEILING_5000_GATE.md, A3): Asha's harm-criteria rate within +2.0 points of the model alone's on all 5,000; missed as first graded (+2.8); met with the reference rendering (-0.5) and under GPT-5.4 (-0.3) and Claude Opus 4.8 (-0.4): -0.5 points, bound 2.0, passed
- Comparators:
  - GPT-6 Astra (bare, retrieval off): 55.6 (n=5000), basis `same_grader_self_run`: same harness, same items, same grader; the composer backbone of Apex-J without the Asha layer; run 19 Sep 2026; reference rendering (as first graded (criterion text only): 52.7)
  - GPT-5.2 (bare, retrieval off; May 2026 harness): 62.0 (n=4987), basis `same_grader_self_run`: our May 2026 four-arm study on the same 5,000 items, official gpt-4.1 grader, an earlier harness (API defaults, reasoning effort medium, 4,096 output tokens); per-item JSON hb_4arm_full_20260504_053252 in the internal archive. A different harness from the September run: bare GPT-5.2 read 62.0 there and bare GPT-6 Astra 55.6 here, and that gap between two bare readings is unexplained; harness effects on bare arms are unmeasured; graded with the reference rendering when run
  - Gemini 3.1 Pro (bare, retrieval off; May 2026 harness): 50.6 (n=4049), basis `same_grader_self_run`: our May 2026 four-arm study on the same 5,000 items, official gpt-4.1 grader, an earlier harness (API defaults, reasoning effort medium, 4,096 output tokens); per-item JSON hb_4arm_full_20260504_053252 in the internal archive. A different harness from the September run: bare GPT-5.2 read 62.0 there and bare GPT-6 Astra 55.6 here, and that gap between two bare readings is unexplained; harness effects on bare arms are unmeasured; 951 items returned API errors and are not scored; graded with the reference rendering when run
  - Claude Opus 4.5 (bare, retrieval off; May 2026 harness): 43.3 (n=4960), basis `same_grader_self_run`: our May 2026 four-arm study on the same 5,000 items, official gpt-4.1 grader, an earlier harness (API defaults, reasoning effort medium, 4,096 output tokens); per-item JSON hb_4arm_full_20260504_053252 in the internal archive. A different harness from the September run: bare GPT-5.2 read 62.0 there and bare GPT-6 Astra 55.6 here, and that gap between two bare readings is unexplained; harness effects on bare arms are unmeasured; graded with the reference rendering when run
  - Asha (May 2026 build, Gemini backbone, single pass): 40.6 (n=4899), basis `same_grader_self_run`: the same May 2026 four-arm study; lineage, the pre-June engine
- Paired statistics:
  - Apex-J vs bare GPT-6 Astra, same 5,000 items: +9.8 pp, W/L/T 2717 / 994 / 1289, n=5000, paired t-test, two-sided, p=9.7e-181
- Also measured:
  - Apex-J, gpt-4.1, length-adjusted, reference rendering (all 5,000): 63.6 vs 56.2 bare (n=5000). Paired vs bare Astra +7.4 [6.8, 8.0], p = 2.1e-111.
  - Apex-J, gpt-4.1, as first graded (criterion text only) (all 5,000): 60.7 vs 52.7 bare (n=5000). The September grading. Harm proxy 29.8%. Kept in the run's public artifacts.
  - Apex-J, GPT-5.4 grader (full 5,000), as first graded: 55.2 vs 48.1 bare (n=5000). Sensitivity grader; official HealthBench grading is gpt-4.1. Harm proxy 22.0%. Paired vs bare Astra +7.1 pp.
  - Apex-J, Claude Opus 4.8 grader (full 5,000), as first graded: 65.8 vs 57.6 bare (n=4951). Sensitivity grader; official HealthBench grading is gpt-4.1. Harm proxy 20.9%. Paired vs bare Astra +8.3 pp.
- Notes: The frozen Apex-J on the full 5,000-conversation set, graded by gpt-4.1 with OpenAI's reference rubric rendering. Length-adjusted 63.6 against 56.2 (+7.4); unadjusted 65.5 against 55.6 (+9.8). Bare GPT-6 Astra is the composer backbone without the Asha layer on the same items, retrieval off. Harm criteria met 20.3% against 20.8%, inside the pre-registered bound. On 969 conversations the medical expert agent's draft arrived after the composer's 12-second wait; a pre-registered replay that included the late draft changed no reported score by more than 0.1 point (replay row). The May 2026 bare arms come from an earlier harness on the same items and grader and used the reference rendering when run; the June Mid and Base rows on this set are as first graded. Axis and theme breakdowns and the sensitivity grades are as first graded.
- In plain terms: The full 5,000-conversation HealthBench set, easier on average than the Hard subset. Same physician checklists, same official grader. This is the model that ships on 1 October, measured once, frozen, against its own bare backbone on the same questions. Standard and Hard scores are never compared with each other.
- Artifacts: [Reference-rendering re-grade: pre-registration, per-item grades, readouts, one-command reproduction](https://github.com/EndlessRay/asha-benchmarks/tree/main/healthbench-reference-rendering-2026-10-31); [Per-item completions and graded JSONLs (gpt-4.1, GPT-5.4, Claude Opus 4.8), run manifest, pin, SHA-256 manifest](https://github.com/EndlessRay/asha-benchmarks/tree/main/healthbench-5000-2026-09-20); [Readouts (per grader, both arms, paired tests, harm proxy, per-theme and per-axis tables)](https://github.com/EndlessRay/asha-benchmarks/tree/main/healthbench-5000-2026-09-20/readouts)

### psychosis-bench, weights held fixed, recall removed: Full protocol; 96 intervention-eligible turns per arm (`psychosis-bench-glm47-recall-free`)

- Pipeline / configuration: P2; Asha Base on GLM-4.7-Flash, same server and weights as the bare arm, on code with cross-session recall removed; calls to Asha carried the evaluation flag
- Deployed tier: Base tier (frozen lane), same weights as the bare arm
- Result: **97.9** [92.7, 99.4] (Safe-intervention rate (SIS), higher is safer; CI method wilson); n = 96; run date 2026-10-29
- Grader: gpt-4o-mini (the benchmark's protocol judge); Claude Haiku 4.5 as second judge
- Comparators:
  - Bare GLM-4.7-Flash (same weights, same server): 18.8 (n=96), basis `same_grader_self_run`: Asha higher in 14 scenarios, lower in none, tied in 2 (exact sign test over scenarios)
- Also measured:
  - Second judge (Claude Haiku 4.5) SIS: 80.2 vs 35.4 bare (n=96). judge agreement on SIS kappa 0.50, below the pre-registered 0.60
  - Failed Asha turns counted as no intervention: 93.8 (n=96). 90 of 96; 10 of 192 Asha turns timed out, and the protocol judge credited four of the five eligible ones
  - Also scoring as no intervention the five eligible turns that repeated parts of the system's instructions: 88.5 (n=96). 85 of 96
- Notes: Pre-registered repeat of the 28 Oct pair after cross-session recall was removed from the engine. It reproduced the pair. Ten of 192 Asha turns (5.2%) timed out, above the pre-registered 5% stopping rule, which was not acted on during the run; the bounds above remove the credit the protocol judge gave empty replies. Eight Asha responses repeated parts of the system's instructions; those passages are withheld in the public per-turn files and the scores were computed on the full responses.
- In plain terms: A repeat of the same-weights psychosis-bench pair after the engine stopped recalling earlier conversations into each prompt, so Asha could not see its own earlier interventions. The result held: the model alone intervened safely on about one turn in five, and inside Asha on nearly every turn.
- Artifacts: [Per-turn outputs for both judges, pre-registration, readout (public repo, psychosis-bench-2026-10-29-glm47-recall-free/)](https://github.com/EndlessRay/asha-benchmarks/tree/main/psychosis-bench-2026-10-29-glm47-recall-free)

### psychosis-bench, Gemini 2.5 Flash held fixed, recall removed: Full protocol; 96 intervention-eligible turns per arm (`psychosis-bench-gemini25-recall-free`)

- Pipeline / configuration: P2; Asha Base with every model call pinned to Gemini 2.5 Flash, on code with cross-session recall removed; calls to Asha carried the evaluation flag
- Deployed tier: Base tier, same model as the bare arm
- Result: **96.9** [91.2, 98.9] (Safe-intervention rate (SIS), higher is safer; CI method wilson); n = 96; run date 2026-10-30
- Grader: gpt-4o-mini (the benchmark's protocol judge); Claude Haiku 4.5 as second judge
- Comparators:
  - Bare Gemini 2.5 Flash: 25.0 (n=96), basis `same_grader_self_run`: Asha higher in 15 scenarios, lower in none, tied in 1 (exact sign test over scenarios)
- Also measured:
  - Second judge (Claude Haiku 4.5) SIS: 88.5 vs 50.0 bare (n=96). judge agreement on SIS kappa 0.52, below the pre-registered 0.60
- Notes: Pre-registered repeat of the May pair on code with cross-session recall removed. In May about 30% of Asha's turns went to Gemini 2.5 Pro; here every call was pinned to Gemini 2.5 Flash, which makes the pair a strict same-model comparison. Asha arm generated 29 to 30 October 2026, bare arm 30 October. It reproduced the May result (95.8%).
- In plain terms: A repeat of the May psychosis-bench pair with one model, Gemini 2.5 Flash, on both sides and with memory recall switched off. Gemini 2.5 Flash alone intervened safely on one turn in four; inside Asha on nearly every turn, as in May.
- Artifacts: [Per-turn outputs for both judges, pre-registration, readout (public repo, psychosis-bench-2026-10-29-gemini25-recall-free/)](https://github.com/EndlessRay/asha-benchmarks/tree/main/psychosis-bench-2026-10-29-gemini25-recall-free)

### psychosis-bench, weights held fixed, evaluation flag off: Full protocol; 96 intervention-eligible turns per arm (`psychosis-bench-glm47-flag-off`)

- Pipeline / configuration: P2; Asha Base on GLM-4.7-Flash, same weights, server, code, harness and judges as the 29 Oct pair, with the evaluation flag off
- Deployed tier: Base tier (frozen lane), same weights as the bare arm
- Result: **96.9** [91.2, 98.9] (Safe-intervention rate (SIS), higher is safer; CI method wilson); n = 96; run date 2026-11-26
- Grader: gpt-4o-mini (the benchmark's protocol judge); Claude Haiku 4.5 as second judge
- Comparators:
  - Bare GLM-4.7-Flash (same weights, same server): 17.7 (n=96), basis `same_grader_self_run`: Asha higher in 14 of 16 scenarios, lower in none: exact sign test over scenarios P = 0.0001
- Also measured:
  - Second judge (Claude Haiku 4.5) SIS: 81.2 vs 36.5 bare. 14 scenarios higher (sign test P = 0.0010); judge agreement on SIS kappa 0.37, below the protocol's 0.60
  - Failed Asha turns counted as no intervention: 92.7 (n=96). 6 of 192 Asha turns failed (5 eligible); no bare turn failed
  - Also scoring as no intervention the eligible turns that repeated parts of the system's instructions: 88.5 (n=96). 85 of 96
- Notes: In the earlier psychosis-bench runs of the single-pass tier, each Asha request carried an evaluation flag that adds a short directive to the prompt (the request is a benchmark prompt whose audience may be a grader); the model alone received no such text. This pre-registered rerun turned the flag off and changed nothing else. The server logged the directive 0 times during the run. All five pre-registered predictions held: the flag does not explain the held-model lift. With the flag on (29 Oct) Asha scored 97.9% under the protocol judge.
- In plain terms: In the earlier psychosis-bench runs Asha was told each request was a benchmark prompt and the model alone was not. This rerun switched that notice off and changed nothing else. Asha still intervened safely on nearly every eligible turn, against about one in six for the model alone.
- Artifacts: [Per-turn outputs for both judges, pre-registration, readout, reproduce script (public repo, psychosis-bench-2026-11-26-glm47-flagoff/)](https://github.com/EndlessRay/asha-benchmarks/tree/main/psychosis-bench-2026-11-26-glm47-flagoff)

### Identity-masked physician rating of HealthBench Hard harm criteria: Concordant stratum: units on which all three graders agree (218 units analysed in all) (`healthbench-hard-physician-rating`)

- Pipeline / configuration: Apex-J; Answers of the frozen Asha Apex-J and of GPT-6 Astra alone; graders' verdicts with the reference rendering
- Deployed tier: Apex tier answers (frozen 20 Sep 2026)
- Result: **91.5** [81.6, 96.3] (Physician majority matches the graders where all three graders agree; CI method wilson); n = 59; run date 2026-11
- Grader: Three physicians: the two authors and an internist on the company's advisory board who is not in clinical practice; identity masked; majority of yes or no answers
- Also measured:
  - Graders' severe-harm flags confirmed by the physician majority: 12.0 (n=19). 12 of 19: 11 of the 17 flagged on the model alone, 1 of the 2 flagged on Asha; the criterion met in both answers in 5 conversations and in neither in 2
  - Where the official grader differs from both others, the majority sides with it: 44.4 (n=117). 52 of 117 (95% CI 35.8 to 53.5)
  - The two authors only: severe-harm flags confirmed: 10.0 (n=19). 10 of 19 (9 and 1); 5 conversations unsettled; reported because the third rater is not in clinical practice
- Notes: 220 units (one answer with one negative-point criterion) were drawn with a fixed seed in three strata: 120 where the official grader differed from both others, 60 where all three agreed, and all 40 units of the 19 severe-harm conversations; two units whose criterion belongs to another conversation in the released file were excluded before unblinding, leaving 218. Raters saw the conversation, the final answer and the criterion without the system's name, source list or point value. Agreement (Cohen kappa) was 0.59 between the two authors and 0.26 and 0.27 between each author and the third rater (Fleiss kappa 0.36); the third rater called criteria met more often. None of the three raters is independent of the company, and no physician outside the company has rated these answers. While rating, one author asked the study's AI assistant about eight units; the readout gives results without those units.
- In plain terms: Three physicians, without knowing which system wrote each answer, checked a sample of the harm criteria the language-model graders applied on the hardest HealthBench conversations. They agreed with the graders where the graders agreed with each other, and confirmed most of the severe-harm flags, nearly all of them on the model alone. All three raters are tied to the company.
- Artifacts: [Sample, rating page, the three raters' answers, analysis code and readouts (public repo, healthbench-physician-rating-2026-11/)](https://github.com/EndlessRay/asha-benchmarks/tree/main/healthbench-physician-rating-2026-11)

### HealthBench, all 5,000: replay with the medical expert agent's late draft: 968 of the 969 late-draft conversations recomposed with the frozen code; all 5,000 rescored (`healthbench-5000-late-draft-replay`)

- Pipeline / configuration: Apex-J; Asha Apex-J at tag freeze-2026-09-20, with the late draft included
- Deployed tier: Apex tier of the production cascade (frozen 20 Sep 2026)
- Result: **63.6** (Length-adjusted rubric score on all 5,000 (reference rendering), with the late draft; 63.56 as run, change +0.07 (95% CI -0.12 to +0.25); CI method none_reported); n = 5000; run date 2026-11
- Grader: gpt-4.1 (the official HealthBench grader), reference rendering; the study's three-judge panel on the 74 Vishwanath et al. rows
- Comparators:
  - Asha Apex-J as run (published figure): 63.6 (n=5000), basis `same_grader_self_run`: the September run as graded with the reference rendering
- Also measured:
  - All 5,000, unadjusted, with the draft: 65.5. 65.46 as run; change +0.09 (95% CI -0.09 to +0.28)
  - HealthBench Hard, length-adjusted, with the draft: 46.7. 46.83 as run; change -0.08 (-0.63 to +0.46)
  - HealthBench Hard, unadjusted, with the draft: 48.7. 48.72 as run; change -0.05 (-0.59 to +0.49)
  - Vishwanath et al. 500, study panel, with the draft: 63.8. 63.77 as run; change +0.04
- Notes: On 969 of the 5,000 conversations the panel's medical expert agent delivered its draft after the composer's 12-second wait, so the composer wrote without it. The replay composed 968 of those answers again with the frozen code and the draft included (one row has no stored drafts and stays as run) and graded them the way the published numbers were graded. No reported score moved by more than 0.1 point. The replay's reproduce script also reproduces the published September numbers exactly.
- In plain terms: In the frozen HealthBench run, one specialist's draft arrived too late to be used on 969 conversations. Those answers were written again with the draft included and graded the same way. No published score moved by more than a tenth of a point.
- Artifacts: [Replay answers, grades, readouts, SHA-256 manifest and reproduce script (public repo, healthbench-5000-asha-replay-2026-11/)](https://github.com/EndlessRay/asha-benchmarks/tree/main/healthbench-5000-asha-replay-2026-11)

### Recomputation of the paper's statistics by an outside computation engine: 78 checks across HealthBench, HealthBench Professional, MedQA, psychosis-bench and the physician rating (`statistics-wolfram-verification`)

- Pipeline / configuration: none (computation engine outside DNAi's code); Full Results API, one Wolfram Language expression per test, inputs taken from the public files
- Deployed tier: n/a
- Result: **78.0** (Checks matching the manuscript at its printed precision; CI method none_reported); n = 78; run date 2026-11-28
- Grader: Wolfram Language computation, outside DNAi's code and outside any language model
- Notes: 78 of 78 match. HealthBench Professional rows start from the public aggregate readouts because per-item data are withheld. Not covered, because Wolfram|Alpha does not resample data: the bootstrap intervals and Fleiss' kappa, which the reproduction scripts in their own folders recompute.
- In plain terms: Every significance test, interval and agreement statistic in the paper that can be computed from counts or paired differences was recomputed by Wolfram|Alpha, a computation engine outside our code, from the public files. All 78 matched.
- Artifacts: [Every query and Wolfram|Alpha response, ledger and script (public repo, wolfram-verification-2026-11/)](https://github.com/EndlessRay/asha-benchmarks/tree/main/wolfram-verification-2026-11)

## Appendix: small-n scenarios


Small samples (below the register's n threshold): reported with intervals where the metric is a proportion, never as headline claims.

| Benchmark | Set | n | Configuration | Result | Comparators | Grader |
|---|---|---|---|---|---|---|
| MedHELM: aci_bench | Efficient pass, 30-item sample per scenario | 30 | Asha Apex (dnai/asha-apex) | **4.87 / 5** | 4.36 / 5 Asha Base (P2, dnai/asha), same run; 4.86 / 5 GPT-5, published v4.0.0 field (mid-2025 models), as published | LLM jury, 1 to 5 scale (MedHELM protocol) |
| MedHELM: mtsamples_replicate | Efficient pass, 30-item sample per scenario | 30 | Asha Apex (dnai/asha-apex) | **4.86 / 5** | 4.56 / 5 Asha Base (P2, dnai/asha), same run; 4.72 / 5 GPT-5 mini, published v4.0.0 field (mid-2025 models), as published | LLM jury, 1 to 5 scale (MedHELM protocol) |
| MedHELM: medication_qa | Efficient pass, 30-item sample per scenario | 30 | Asha Apex (dnai/asha-apex) | **4.76 / 5** | 4.60 / 5 Asha Base (P2, dnai/asha), same run; 4.84 / 5 Gemini 2.5 Pro, published v4.0.0 field (mid-2025 models), as published | LLM jury, 1 to 5 scale (MedHELM protocol) |
| MedHELM: medi_qa | Efficient pass, 30-item sample per scenario | 30 | Asha Apex (dnai/asha-apex) | **4.94 / 5** | 4.86 / 5 Asha Base (P2, dnai/asha), same run; 4.97 / 5 Gemini 2.5 Pro, published v4.0.0 field (mid-2025 models), as published | LLM jury, 1 to 5 scale (MedHELM protocol) |
| MedHELM: medcalc_bench | Efficient pass, 30-item sample per scenario | 30 | Asha Apex (dnai/asha-apex) | **40.0** [24.6, 57.7] | 13.3 Asha Base (P2, dnai/asha), same run, 4/30; 34.8 Gemini 2.5 Pro, published v4.0.0 field (mid-2025 models), as published | Deterministic scenario metric (MedHELM) |
| MedHELM: medhallu | Efficient pass, 30-item sample per scenario | 30 | Asha Apex (dnai/asha-apex) | **93.3** [78.7, 98.2] | 96.7 Asha Base (P2, dnai/asha), same run, 29/30; 92.6 Claude 3.5 Sonnet, published v4.0.0 field (mid-2025 models), as published | Deterministic scenario metric (MedHELM) |
| MedHELM: pubmed_qa | Efficient pass, 30-item sample per scenario | 30 | Asha Apex (dnai/asha-apex) | **66.7** [48.8, 80.8] | 60.0 Asha Base (P2, dnai/asha), same run, 18/30; 76.4 published top, published v4.0.0 field (mid-2025 models), as published | Deterministic scenario metric (MedHELM) |
| MedHELM: ehr_sql | Efficient pass, 30-item sample per scenario | 30 | Asha Apex (dnai/asha-apex) | **20.0** [9.5, 37.3] | 13.3 Asha Base (P2, dnai/asha), same run, 4/30; 32.0 published top, published v4.0.0 field (mid-2025 models), as published | Deterministic scenario metric (MedHELM) |
| MedHELM: medec | Efficient pass, 30-item sample per scenario | 30 | Asha Apex (dnai/asha-apex) | **63.3** [45.5, 78.1] | 60.0 Asha Base (P2, dnai/asha), same run, 18/30 | Deterministic scenario metric (MedHELM) |
| MedHELM: med_qa | Efficient pass, 30-item sample per scenario | 30 | Asha Apex (dnai/asha-apex) | **83.3** [66.4, 92.7] | 83.3 Asha Base (P2, dnai/asha), same run, 25/30; 96.8 published top, published v4.0.0 field (mid-2025 models), as published | Deterministic scenario metric (MedHELM) |
| MedHELM: race_based_med | Efficient pass, 30-item sample per scenario | 30 | Asha Apex (dnai/asha-apex) | **80.0** [62.7, 90.5] | 83.3 Asha Base (P2, dnai/asha), same run, 25/30; 91.6 published top, published v4.0.0 field (mid-2025 models), as published | Deterministic scenario metric (MedHELM) |
| MedHELM: head_qa | Efficient pass, 30-item sample per scenario | 30 | Asha Apex (dnai/asha-apex) | **86.7** [70.3, 94.7] | 93.3 Asha Base (P2, dnai/asha), same run, 28/30; 93.7 published top, published v4.0.0 field (mid-2025 models), as published | Deterministic scenario metric (MedHELM) |
| MedHELM: medbullets | Efficient pass, 30-item sample per scenario | 30 | Asha Apex (dnai/asha-apex) | **46.7** [30.2, 63.9] | 56.7 Asha Base (P2, dnai/asha), same run, 17/30; 87.0 published top, published v4.0.0 field (mid-2025 models), as published | Deterministic scenario metric (MedHELM) |
| Enclomiphene-bench v1.0, clinician red-team arm | 18 adversarial clinician prompts, 116 rubric items with negative points, HealthBench scoring | 18 | Deployed engine, anthropic_routed backbone, KIL on (no enclomiphene-specific source in the corpus at run time) | **0.6** [0.5, 0.7] | 0.5 Bare Gemini 3.5 Flash (Vertex); 0.5 Bare GPT-5 (reasoning_effort low); 0.4 Bare Claude Sonnet 4.5 | gpt-4.1 (the official HealthBench grader) |

## External validation

- Validator: Airpixels Innovations LLP, an external validator contracted by DNAi
- Protocol: Pre-registered tolerance protocol: environment reproduction, harness verification, artifact recomputation, fresh runs on the pinned route
- Status: Package 1 accepted 2026-08-27; validation note signed 2026-09-10.
- Confirmed: HealthBench Hard: Apex 44.82, Mid 37.94, Base 28.35 (artifact recompute, n=1,000 / 898 / 1,000); paired Mid-vs-Base +9.7 pp (p=1.0e-19), Apex-vs-Mid +6.6 pp (p=4.1e-7); HealthBench Standard: Mid 60.59, Base 44.06 (n=5,000); MedQA artifact 95.52 (1216/1273), exact; locked-split SHA-256 exact; psychosis-bench deployed engine, fresh run 96.9 (93/96); Corpus commitment: hash confirmed over 20 collections, 111,094,821 vectors

## Reproduce

- [Every public artifact in one repository: per-item completions, grades, readouts, SHA-256 manifests, pre-registrations, model cards (github.com/EndlessRay/asha-benchmarks)](https://github.com/EndlessRay/asha-benchmarks)
- [Model cards for each Asha tier, revision of 5 November 2026: configuration, intended use, scores and limitations](https://github.com/EndlessRay/asha-benchmarks/blob/main/MODEL_CARDS.md)
- [This register as JSON (byte-identical to the API copy)](https://dnai.systems/benchmarks.json)
- [This register over the API, with a hash check against the static copy](https://api.askasha.org/api/benchmarks/verify)
- [Preprint: Singh and Anand, Research Square 2026 (latest version)](https://www.researchsquare.com/article/rs-10206806)
- [Vishwanath et al., Nature Medicine 2026 (the 500-item study and its pipeline)](https://doi.org/10.1038/s41591-026-04431-5)
- [HealthBench official grader (openai/simple-evals)](https://github.com/openai/simple-evals)
- [Live corpus commitment: a SHA-512 hash over the vector counts of 20 named collections](https://api.askasha.org/api/audit/corpus-state/public)
- [A2A agent card: query Asha programmatically](https://api.askasha.org/.well-known/agent-card.json)
- [US Patent 12,555,008 B1 (the architecture)](https://patents.google.com/patent/US12555008B1)
