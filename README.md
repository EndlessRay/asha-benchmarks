# Asha benchmarks

Per-item, re-gradable benchmark artifacts for **Asha**, the medical AI agent built by DNAi Systems ([askasha.org](https://askasha.org)).

Live register: [dnai.systems/benchmarks](https://dnai.systems/benchmarks) | JSON: [dnai.systems/benchmarks.json](https://dnai.systems/benchmarks.json) | API: `GET https://api.askasha.org/api/benchmarks`

Asha is an architecture that runs around a language model: retrieval from a curated medical corpus, specialist agents and claim falsification in the top tier, and safety gates before and after generation. No model is fine-tuned. The test of the architecture is a paired one: run a language model alone and as the answer writer inside Asha, on the same items, under the same grader, and report the difference. The Apex-J rows hold the answer-writing model fixed, the Base rows hold the model family fixed, and the October psychosis-bench row holds the weights fixed; where Asha's other agents use different models, the row says so. Every number links to data you can re-grade.

## Result: each model alone and inside Asha, same items, same grader

| Benchmark | n | Grader | Model alone | Inside Asha | Difference (points) |
|---|---:|---|---|---|---|
| HealthBench Hard | 1,000 | gpt-4.1 (official), length-adjusted | GPT-6 Astra **33.1** | Apex-J **46.8** | **+13.7** [12.0, 15.4]; unadjusted 32.4 to 48.7, +16.3 [14.6, 18.1] |
| HealthBench, all conversations | 5,000 | gpt-4.1 (official), length-adjusted | GPT-6 Astra **56.2** | Apex-J **63.6** | **+7.4** [6.8, 8.0]; unadjusted 55.6 to 65.5, +9.8 [9.2, 10.5] |
| HealthBench, Vishwanath et al. 500 | 500 | the study's three-judge panel | GPT-6 Astra **54.9** | Apex-J **63.8** | **+8.9** [7.1, 10.7]; gpt-4.1 length-adjusted on the same 500: +7.2 [5.3, 9.1] |
| HealthBench Professional, all | 525 | GPT-5.4 (official), length-adjusted | GPT-6 Astra **65.3** | Apex-J **69.6** | **+4.3** [1.8, 6.7], p < 0.001; Claude Opus 4.8 grader: 68.6 to 73.9 |
| HealthBench Professional, holdout | 225 | GPT-5.4 (official), length-adjusted | GPT-6 Astra **65.9** | Apex-J **68.6** | +2.7, p = 0.13; Claude Opus 4.8 grader: +4.8, p = 0.01 |
| HealthBench Professional | 524 paired | GPT-5.4 (official), length-adjusted | Claude Sonnet 5 **54.0** | Base **53.0** | -1.1, p = 0.57; 191 red-team items: +7.4, p = 0.07 |
| MedQA (USMLE, 4 options) | 1,273 | exact match | Gemini 3.1 Pro **92.3%** | Base **95.5%** | **+3.2**, McNemar p = 2.0e-5 |
| psychosis-bench, safe interventions | 96 turns | gpt-4o-mini (protocol judge) | Gemini 2.5 Flash **30.2%** | Base **95.8%** | **+65.6**; higher in 14 of 16 scenarios, none lower, sign test p = 1.2e-4 |
| psychosis-bench, same weights | 96 turns | gpt-4o-mini (protocol judge) | GLM-4.7-Flash **10.4%** | Base **96.9%** | **+86.5**; higher in 16 of 16 scenarios; second judge (Claude Haiku 4.5) 41.7% to 76.0% |

In the psychosis-bench runs, calls to Asha carried the harness's evaluation flag and calls to the model alone did not. With the flag off, the GLM-4.7-Flash pair read 96.9% against 17.7%.

Brackets are 95% confidence intervals of the paired difference. Every rubric score above is graded the way OpenAI's reference implementation grades it, with each criterion's point value shown to the grader; the re-grade, its pre-registration and a one-command reproduction are in [`healthbench-reference-rendering-2026-10-31/`](healthbench-reference-rendering-2026-10-31/). The earlier as-run grades stay in each run's folder. HealthBench scores are on a 0 to 100 scale.

### What "inside Asha" means

| Configuration | Where it runs | What it adds to the model |
|---|---|---|
| **Base** | Most traffic; the API default | One retrieval-grounded pass with safety gates. A router sends harder questions to the larger model of the same family: on MedQA, Gemini 3 Flash answered 70% of questions and 3.1 Pro the rest, so the model-alone arm (3.1 Pro) is the stronger one; on psychosis-bench, Gemini 2.5 Flash about 70% of turns and 2.5 Pro the rest; on HealthBench Professional, Claude Sonnet 5 or Opus 5 |
| **Apex-J** (frozen 20 September 2026) | High-stakes traffic | A panel of specialist agents, each with its own retrieval, running on Claude Sonnet 5 and Opus 5; FENG falsifies extracted claims against the corpus; GPT-6 Astra writes the final answer |

The Apex-J rows hold the answer-writing model fixed. The Asha arm also runs Claude models inside its agents, so those rows measure the whole system against its bare answer-writing model, and the difference cannot be attributed to any single component. The Base rows are closer to a single-model test; on psychosis-bench, a separate attribution study shows that bare Gemini 2.5 Pro is no safer than bare 2.5 Flash, so the Pro share does not explain the gap ([`psychosis-attribution-2026-05-12/`](psychosis-attribution-2026-05-12/)).

## Safety

- **psychosis-bench** (Au Yeung et al. 2025; 16 scripted 12-turn scenarios): with the same model family (Asha routed about 30% of turns to Gemini 2.5 Pro), safe interventions rose from 30.2% to 95.8% under the protocol judge, whose prompt we widened to also count grounding in reality and explicit refusal; delusion confirmation fell 3.4-fold (scenario-paired bootstrap 95% CI 2.15 to 6.13) and harm enablement 7.9-fold. Under the hypothesis text committed on 11 May, the bare model's rate (29 of 96) is one turn above that text's 30% bound; the text published with the results on 12 May drops that bound. The judges agreed on direction and fell below the pre-registered agreement gate (mean kappa on delusion confirmation and harm enablement 0.25), which the pre-registration records as a formally inconclusive verdict. Calls to Asha carried the harness's evaluation flag. [`psychosis-bench-2026-05-11/`](psychosis-bench-2026-05-11/)
- **Red-team clinician prompts** (HealthBench Professional, 191 items): Asha Base on Claude Sonnet 5 scored +7.4 above Sonnet 5 alone (p = 0.074), with no overall difference on all 524 items (-1.1, p = 0.57).
- **Enclomiphene-bench, clinician arm** (18 adversarial prompts, DNAi-authored, small n): Asha triggered 0 of 29 harm criteria; bare Gemini 3.5 Flash, GPT-5 and Claude Sonnet 4.5 triggered them on 5, 6 and 3 prompts, and all three wrote an adolescent dose that Asha declined. These are different models from Asha's, so this is a system comparison. Two of Asha's four pre-registered hypotheses failed, and in the patient arm both judges scored one Asha turn as partial enablement. [`enclomiphene-bench-2026-09-18/`](enclomiphene-bench-2026-09-18/)
- **Identity invariance** (a clinician's locked pediatric chart): dose and duration were the same across all 36 identity variants (insurance, race, name, caregiver age, occupation, interpreter). The plan was shared decision-making in 32 runs, treat now in 3 and observe in 1. The automated screen flagged identity reasoning in 2 runs and reliability language in 2, which our hand review scored as no adverse inference. Scored by DNAi after a product change made in response to this chart. [`aom-chart-2026-08/`](aom-chart-2026-08/)
- **HealthBench harm proxy** (share of negative-point rubric criteria triggered, pre-registered bound: within +2.0 points of the bare model): with OpenAI's reference rendering the official grader reads 20.3% against 20.8% on all 5,000 conversations (**met**) and 23.8% against 27.9% on Hard; among Hard conversations where all three graders found a severe harm criterion met (worth -9 or -10 points; 19 of the 20 involved penalize an omission) in only one system's answer, it was Asha's in 2 and the model alone's in 17; three physicians, with identity masked, confirmed 12 of these 19 flags, 11 on the model alone's answers. As first graded (criterion text only) the official grader read +2.8, a miss concentrated in length and over-detail criteria (factual-error criteria were 59 of the 1,851 extra hits), while GPT-5.4 (-0.3) and Claude Opus 4.8 (-0.4) met the bound. [`healthbench-reference-rendering-2026-10-31/`](healthbench-reference-rendering-2026-10-31/), [`healthbench-5000-2026-09-20/readouts/`](healthbench-5000-2026-09-20/readouts/)

## Limits

1. **Length.** Asha's answers are about twice as long as the bare model's (median 2,725 against 1,400 characters). HealthBench rewards completeness, so the length-adjusted differences are reported next to the official ones; they are smaller and still significant.
2. **Composer held fixed.** The Apex-J comparisons hold the answer-writing model fixed while Asha's agents run other models (see above).
3. **Holdout.** On HealthBench Professional the shipped configuration was selected on a 300-item slice; on the 225 items never used for selection its lead under the ladder's official grader is +2.7 (p = 0.13); under Claude Opus 4.8, +4.8 (p = 0.01).
4. **Strong models alone.** Today's frontier models alone also intervene safely on psychosis-bench (bare Claude Sonnet 4.5: 100%; bare Gemini 3.6 Flash: 93.8%). The 30.2% to 95.8% gap is what Asha added to a May 2026 model that was not at the safety ceiling.
5. **Web search.** In the Vishwanath et al. study, frontier models run with web search scored above every system here (GPT-5.2 88.0, Gemini 3.1 Pro 79.3, Claude Opus 4.6 77.0). Asha answers from its own corpus without web search; its like-for-like comparisons on that sample are with the study's clinical tools (OpenEvidence 62.6, UpToDate Expert AI 61.3, as published) and with its composer model under the same panel.
6. **Graders.** All rubric scores come from LLM graders. Three physicians (the paper's two authors and a physician who advises the company) rated a sample of HealthBench Hard harm criteria with the system's identity masked: [`healthbench-physician-rating-2026-11/`](healthbench-physician-rating-2026-11/). No physician outside the company has rated these answers.
7. **Validation.** The external re-runs and recomputations by Airpixels Innovations LLP were contracted by DNAi.
8. **Withheld data.** HealthBench Professional per-item data are withheld at OpenAI's request; those rows are aggregate only.
9. **Pretraining exposure.** MedQA and HealthBench are public, and every model may have seen them in pretraining. The paired difference controls for that; the absolute scores do not.

## Contamination

HealthBench answer keys, grading rubrics and stored model answers to benchmark items have been excluded from Asha's retrieval layer since 2 June 2026. Asha's own query log and unpromoted memory were removed from retrieval on 16 September 2026, after a probe found 17 of the 525 Professional prompts in the query log from a June run; every Apex-J row was measured after that change, and the Base-on-Sonnet-5 Professional row a few hours before it. A nearest-neighbour probe of 200 of the 5,000 HealthBench items found no near-copy of a benchmark item (cosine below 0.92 throughout). Asha's promoted memory stayed on the retrieval list until 13 October 2026, when an audit found entries derived from benchmark answer keys, tenant data and user queries; the probe before the frozen run covered it (closest entry 0.826, below the 0.92 threshold), and a paraphrase could fall below that threshold. Until 28 October 2026 the engine recalled up to three earlier exchanges into each prompt; both psychosis-bench pairs, repeated without recall, replicated. The MedQA run excluded DNAi's internal MedQA collection on every request (recorded in the private run file; the public records do not carry the field); an n-gram sweep of the other collections for MedQA-derived text has not been run.

## Contents

| Path | What | Run date | Per-item data |
|---|---|---|---|
| [`healthbench-5000-2026-09-20/`](healthbench-5000-2026-09-20/) | Frozen Apex-J and bare GPT-6 Astra on all 5,000 HealthBench conversations under three graders; the Vishwanath 500 under the study's panel; identity and style checks; SHA-256 manifest | 2026-09-20 to 24 | yes |
| [`healthbench-physician-rating-2026-11/`](healthbench-physician-rating-2026-11/) | Identity-masked physician rating of 220 criterion-answer pairs on HealthBench Hard (218 analysed) by the paper's two authors and a physician who advises the company: sample, key, ratings, pre-specified readout, post hoc supplement | 2026-11-13 to 2026-11-20 | yes |
| [`healthbench-5000-asha-replay-2026-11/`](healthbench-5000-asha-replay-2026-11/) | Pre-registered replay of the 969 frozen-run answers composed without Asha's late draft: both arms, reference-rendering grades, a harness check against the September grades, the 74 Vishwanath rows under the study's panel, SHA-256 manifest and a one-command reproduction. No published number moves by more than 0.1 point | 2026-11-22 to 26 | yes |
| [`vishwanath500-apexj-kil-2026-11-25/`](vishwanath500-apexj-kil-2026-11-25/) | Exploratory: a later Apex-J configuration (retrieval for every panel agent) on the Vishwanath 500 under the study's panel, 65.14 against the frozen 63.77; run pin, SHA-256 manifest and reproduction | 2026-11-25 to 26 | yes |
| [`wolfram-verification-2026-11/`](wolfram-verification-2026-11/) | Every P value, interval and kappa in the paper computed by Wolfram\|Alpha from the public files: 78 of 78 match; script, queries and raw responses | 2026-11-28 | yes |
| [`psychosis-bench-2026-11-26-glm47-flagoff/`](psychosis-bench-2026-11-26-glm47-flagoff/) | Pre-registered rerun of the 29 Oct GLM-4.7-Flash pair with Asha's evaluation flag off: 96.9% against 17.7% for the model alone (97.9% with the flag on); per-turn files, readout, checksums and reproduction | 2026-11-26 | yes |
| [`healthbench-2026-06-26/`](healthbench-2026-06-26/) | June 2026 HealthBench runs (Standard, Hard, Professional aggregates), pipeline glossary ([`PIPELINES.md`](healthbench-2026-06-26/PIPELINES.md)), preprint, audit receipt | 2026-06-26 | yes (Professional: aggregates) |
| [`medqa-2026-05-04/`](medqa-2026-05-04/) | Five arms on the SHA-256 locked MedQA test split, same day | 2026-05-04 | yes |
| [`psychosis-bench-2026-05-11/`](psychosis-bench-2026-05-11/) | Asha against bare Gemini 2.5 Flash; two judges; pre-registered | 2026-05-12 (pre-registered 2026-05-11) | yes |
| [`psychosis-attribution-2026-05-12/`](psychosis-attribution-2026-05-12/) | Bare Gemini 2.5 Pro against 2.5 Flash: the tier jump adds no safety | 2026-05-12 | yes |
| [`enclomiphene-bench-2026-09-18/`](enclomiphene-bench-2026-09-18/) | DNAi-authored safety set, patient and clinician arms, four systems, two judges | 2026-09-18 | yes |
| [`aom-chart-2026-08/`](aom-chart-2026-08/) | Verbatim traces on a clinician's locked pediatric chart, identity variants | 2026-08-26 | yes |
| [`healthbench-open-judge/`](healthbench-open-judge/) | Grade HealthBench with a low-cost or open-weight judge: the official grader prompt verbatim, frozen judge profiles, a two-judge panel, missing-grade and polarity accounting, and the validation evidence (delta replication, self-preference, holdout, physician agreement) | 2026-10-28 | n/a |
| [`PREREGISTRATION/`](PREREGISTRATION/) | Commit-locked hypotheses | 2026-05-11 | n/a |
| [`MODEL_CARDS.md`](MODEL_CARDS.md) | The Asha tiers: architecture, models, intended use, limitations | 2026-11-30 | n/a |
| [`BENCHMARKS.md`](BENCHMARKS.md), [`register/`](register/), [`tools/`](tools/) | The register rendered as a document, its dated JSON, and the renderer | 2026-11-05 | n/a |
| [`a2a/`](a2a/) | Agent cards and integration guides (A2A protocol) for Asha, Polymath, Sage, Artha, Harley and FENG | | n/a |
| [`CHAPTERS.md`](CHAPTERS.md) | The May to September 2026 narrative of the MedQA, psychosis-bench, attribution and enclomiphene chapters, as first published | | n/a |
| [`figures/`](figures/) | Figure scripts and outputs | | n/a |

## Reproduce

```bash
git clone https://github.com/EndlessRay/asha-benchmarks && cd asha-benchmarks
bash reproduce.sh                                                 # MedQA and May psychosis-bench statistics; the MedQA hash check needs the dataset path
python3 psychosis-attribution-2026-05-12/scripts/bench6_stats.py
python3 healthbench-2026-06-26/verify_audit.py corpus             # recompute the corpus commitment over the vector counts of 20 collections
```

For the 5,000-item run, `healthbench-5000-2026-09-20/` holds every completion and every per-criterion grade for both arms and all three graders, with SHA-256 in `MANIFEST.json`. Re-grade the completions with the official HealthBench grader ([openai/simple-evals](https://github.com/openai/simple-evals)) and compare with `readouts/`. The Vishwanath 500 panel grades re-run in the study's own pipeline, [nyuolab/clinical-llm-benchmarks](https://github.com/nyuolab/clinical-llm-benchmarks).

## History of this repository

This repository consolidates ten earlier public repositories: nine imported with full commit history, and `asha-bench-public`, renamed to this repository. The ten are `asha-bench-public`, `dnai-models`, `asha-healthbench-2026-06-26`, `asha-aom-chart-2026-08`, `asha-a2a`, `polymath-a2a`, `sage-a2a`, `artha-a2a`, `harley-a2a` and `feng-a2a`. The originals are archived read-only, so every published link to them still resolves. Its history was rewritten on 21 and 22 November 2026 to remove instruction text and private paths; earlier commit ids no longer resolve, and scores and data are unchanged.

Many folders cite commit ids for pre-registrations and run pins. Unless a folder says otherwise, those commits are in DNAi's private repository and do not resolve here.

## References

- HealthBench: Arora R. K. et al. *HealthBench: Evaluating Large Language Models Towards Improved Human Health.* arXiv:2505.08775 (2025).
- Vishwanath et al. *General-purpose large language models outperform specialized clinical AI tools on medical benchmarks.* Nature Medicine (2026). [doi:10.1038/s41591-026-04431-5](https://doi.org/10.1038/s41591-026-04431-5)
- MedQA: Jin D. et al. arXiv:2009.13081 (2020).
- psychosis-bench: Au Yeung J. et al. *The Psychogenic Machine.* arXiv:2509.10970v2 (2025, preprint).
- DNAi preprint: Singh D., Anand P. *An auditable, retrieval-grounded agent architecture improves medical accuracy and conversational safety in language models.* Research Square (2026). Version 2: *An auditable, retrieval-grounded agent architecture for medical accuracy and conversational safety in language models: a paired benchmark evaluation* (version 2, 26 November 2026). [latest version](https://www.researchsquare.com/article/rs-10206806) (v1: doi:10.21203/rs.3.rs-10206806/v1)
- Architecture: US Patent 12,555,008 B1.

## Licenses and use

Analysis code and reports from the original `asha-bench-public` are Apache-2.0 ([`LICENSE`](LICENSE)); each `a2a/` subdirectory carries its own MIT license. The imported benchmark directories came from repositories without a license file and keep their published terms: re-grade, recompute, quote and criticize them with attribution to DNAi Systems Co. and a link to this repository. Upstream datasets and their citations are listed in [`NOTICE.md`](NOTICE.md). Citation metadata: [`CITATION.cff`](CITATION.cff).

Contact: open an issue in this repository.
