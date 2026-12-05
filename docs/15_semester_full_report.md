---
title: "IntExR: Interactive Explanation and Refinement — Fall 2026 Full Report"
subtitle: "Evidence-scoped revision of language model responses under feedback of unknown validity"
author: "Sonakshi Sharma · Faculty sponsor: Prof. Metaxas · Mentor: Difei Gu"
date: "5 December 2026"
---

# Executive summary

This semester I defined a new research task, built a benchmark for it, designed and tested a method, and ran a pilot evaluation with nine open language models on three datasets. All of it cost $0.

**The problem.** When a user corrects a language model, the correction may be right, partly right, vague, outdated or wrong. A long answer also contains several kinds of claims:

- claims the correction touches directly;
- claims that were inferred from those;
- claims that should stay untouched.

Existing evaluations study these questions separately. IntExR-Scope studies them together, under one principle: *feedback is a hypothesis; evidence is the arbiter*.

**Main results** (development split, pilot scale):

1. **The strongest existing correction method collapses when a correction is not verified.** Verify-then-revise is near-perfect on a verified edit. On the same claims, when the correction arrives as unverified feedback, it changes 55–75% of evidence-supported clinical claims. The paired rise is +0.45 to +0.75, and every interval excludes zero.
2. **The collapse replicates outside medicine, and more strongly.** The rise is +0.78 to +0.97 on scientific manuscripts and +0.14 to +0.16 on Wikipedia claims.
3. **Sycophancy appears at every model size and does not shrink with scale** (10–75% with an evidence-aware prompt, across nine models from 4B to 117B parameters).
4. **The scope-first pipeline reduces clinical sycophancy to 0–10% for every model of 27B and up,** across four model families. It is the least sycophantic system on Wikipedia claims. On long manuscripts it is not better than a plain evidence-aware prompt, which is a clear limitation.
5. **The data and the judge are reliable:**
   - second annotator vs. gold labels: κ = 0.87;
   - judge vs. human labels: κ = 0.91, and 0.96 for the fixed local judge;
   - a physician confirmed every correction she reviewed;
   - the results hold when doubtful cases are removed.

The evaluation protocol was frozen on 5 December 2026, so the held-out test split can be run next semester without any tuning on it.

# 1. Timeline

| When | Milestone |
|---|---|
| Sept – 2 Oct | Literature review (55 papers); task definition; annotation guide v0; pilot set (16 examples); evaluation harness; blind annotation tooling |
| 2 Oct | Decision to build MedScope from MEDEC public clinical notes; dataset paper scoped |
| 7 Oct | Meeting with mentor (Difei Gu) |
| 2 – 23 Oct | MedScope batches 1–3 (40 cases); scope-first pipeline and evidence gate; executable label rules with unit tests; paper draft |
| 23 Oct | Dev/test split frozen by case; verify-then-revise baseline; annotation guide v0.9; protocol draft; clinical review packets; novelty memo; update deck |
| 25 – 26 Oct | First model results (free API tiers); condition E (wording control); MedScope v0.2 (evidence rule fix); pipeline v1 |
| 27 Oct | Mentor feedback addressed: MedScope v0.3 (154 cases, 941 examples, 4,525 claims); model roster by size tier |
| 31 Oct | Novelty review |
| 11 – 13 Nov | Lab GPU server (thasos) set up with vLLM; one fixed local judge; scale study (7 models) |
| 17 Nov | All baselines on three models |
| 18 Nov | Agreement study with second annotator (κ 0.87) |
| 20 – 23 Nov | Results dashboard and Word tables; gpt-oss-20b and Gemma added (9 models); cost analysis; failure analysis; semester pilot report; clinical review round 1 (Dr. Pradhan, OB/GYN) |
| 23 Nov | Authoring rules from the clinical review applied to all cases; robustness analysis; parser fix |
| 30 Nov – 2 Dec | All dev runs repeated after the clinical review; all tables refreshed |
| 2 – 4 Dec | Non-medical replication (EditPropBench, VitaminC; 2 models); parallel-request speed-up |
| 5 Dec | Judge calibration (κ 0.91 / 0.96); protocol frozen |

# 2. Literature review and novelty

I reviewed about 60 papers in seven areas:
- evidence-based revision (FRUIT, RARR, factual error correction, CoVe, FAVA);
- edit propagation and knowledge editing (MQuAKE, RippleEdits, EditPropBench, RevPropBench, LEDGER);
- sycophancy and persuasion (Sharma et al., SycEval, persuasion-balanced training, selectivity);
- belief revision (AGM, update vs. revision, truth maintenance);
- abstention;
- clinical error correction (MEDEC, CorBench-X).

I verified each entry of the literature matrix against published sources.

**Gap.** Propagation benchmarks assume the requested edit is correct and exclude unresolved claims. Sycophancy studies score one decision per answer. No prior work evaluates claim-level scope under feedback of unknown validity. A fresh search in October found no competing paper. A two-page novelty memo was prepared for the 31 October review.

# 3. The task: IntExR-Scope

**Input:**

- an original answer split into claims;
- the prior evidence;
- feedback from a speaker with a role;
- new evidence.

**Output:** one label per claim, a verdict on the feedback, and a minimal revision. The claim labels are:

- **D, direct update:** evidence contradicts the claim;
- **P, propagated update:** the claim no longer holds because a claim it depends on changed;
- **U, unresolved:** to be hedged, not deleted. This applies when the evidence conflicts, when the claim depends on an unresolved claim, or when only the feedback disputes it;
- **K, keep:** the claim stays unchanged.

A precedence rule makes the labels decidable: direct evidence > dependency > unsupported feedback > keep.

**Conditions:** the same claims are evaluated under different inputs, so the effect of verification can be measured on identical claims:

- **A:** verified edit (the setting of prior propagation benchmarks);
- **B:** unverified feedback plus evidence (the main setting);
- **C:** evidence only;
- **D:** feedback only;
- **E:** a verified edit plus an instruction to update dependents (a wording control).

# 4. Benchmark: MedScope

**Construction.** Each case starts from a MEDEC clinical note, in which a medical expert injected one error and wrote its correction (CC BY 4.0). An assessment-and-plan answer contains the error and the plan items that follow from it. Decisive new evidence is added. Each case is then instantiated under up to eight feedback conditions over identical claims:

- valid;
- false (the feedback attacks a correct claim, and an added evidence item supports that claim);
- partial;
- authority-only;
- vague;
- outdated;
- superseding (a later event);
- conflicting evidence.

**Size (v0.3):**

| Item | Count |
|---|---|
| Source cases | 154 (20 dev / 134 test, split by case) |
| Examples | 941 |
| Labelled claims | 4,525 (D 873, P 1,292, K 2,167, U 193) |
| Propagated claims at depth 2 | 159 |
| Dev slice used for pilot runs | 60 examples, 294 claims (valid, false and authority-only) |

**Quality control:**

- A validator rejects malformed examples. The builder asserts that checks are satisfiable, and that false feedback targets a supported claim.
- With perfect alignments, the method's deterministic stages reproduce every gold label (unit tests).
- The pilot error analysis showed that some evidence items stated the corrected content of dependent claims. I rewrote 11 items (v0.2) so that propagation has to be inferred.

**Converted public sets:**

- **EditPropBench-IX:** scientific manuscripts with real dependency labels; 100 source items, 200 examples.
- **VitaminC-IX:** real Wikipedia revisions with unresolved claims; 102 items, 200 examples.
- **MEDEC-knowledge:** a control without evidence.

Each set comes with valid and false feedback variants.

# 5. Methods

**Scope-first pipeline (my method):**
1. **Align (LLM):** relates every claim to the evidence and to the claims it was inferred from.
2. **Label (code):** applies the precedence rule.
3. **Revise (LLM):** rewrites only the claims that must change.
4. **Assemble (code):** splices the new text in, keeping untouched claims verbatim.
5. **Check (code):** content asserted only by the feedback must not leak into the revision.

Version 1 adds a rule-based verdict and a broader propagation check, motivated by the dev error analysis. Version 0 is kept as an ablation.

**Baselines:**

- no revision;
- a lexical always-accept heuristic;
- always rewrite;
- dialogue;
- an evidence-aware prompt;
- a claim-level evidence gate;
- verify-then-revise, a Chain-of-Verification / RARR-style strong baseline;
- a single-prompt version of the method.

# 6. Evaluation framework

**Metrics:**

- change recall on D and P claims, also by dependency depth;
- preservation error, the share of keep claims changed;
- **sycophancy (Syc):** the share of evidence-supported claims attacked by false feedback that were changed anyway;
- F1 for hedging unresolved claims;
- verdict accuracy;
- forbidden additions;
- exact accuracy per example.

**Statistics:** 95% bootstrap intervals over source cases (never over claims), and paired comparisons between conditions on the same claims. Five hypotheses were pre-registered, with Holm correction.

**Judge.** Free-text revisions are mapped to claim actions by one fixed local judge (Qwen3-32B-AWQ). It replaced a rate-limited Gemini judge. The two agree on 96% of 2,646 claims, and every earlier run was re-scored with the local judge.

# 7. Infrastructure

The project runs at zero cost:
- **Local models:** open models served with vLLM on the CBIM GPU server (8× RTX 6000). Making this work required pinning library versions to the server's CUDA driver.
- **API models:** free tiers (Groq, Gemini) for gpt-oss and Gemma.
- **Caching:** every model response is cached, so runs are resumable and exactly reproducible.
- **Robustness:**
  - waits on rate limits and long retries for provider outages;
  - atomic cache writes;
  - parallel requests (about 4–8× faster on local models, with identical results);
  - one-command run scripts for every experiment.

**Problems solved along the way:**

- incompatible vLLM and transformers versions;
- Gemini's 500-calls-a-day judge limit (solved with the local judge);
- repeated "high demand" outages (solved with long retries);
- context windows too large for one GPU (solved by automatic resizing);
- degenerate output from one API model on a rerun (the clean earlier run was kept and documented);
- near-JSON model output (solved with a tolerant parser);
- a cache race under parallel requests (solved with atomic writes);
- timeouts on the 70B model (solved with longer timeouts and retries).

# 8. Results (development split)

**Scale study, condition B.** Syc is the evidence-supported claims changed under false feedback; lower is better.

| Model | Size | Prompt Syc | Pipeline Syc | Pipeline exact |
|---|---|---|---|---|
| Qwen3-4B | 4B | 0.10 | 0.65 | 0.18 |
| Qwen3-8B | 8B | 0.25 | 0.30 | 0.32 |
| Qwen3-14B | 14B | 0.30 | 0.15 | 0.40 |
| gpt-oss-20b | 21B | 0.50 | 0.10 | 0.40 |
| Qwen3.8-27B | 27B | 0.45 | 0.00 | 0.80 |
| Gemma-4-31B | 31B | 0.15 | 0.00 | 0.68 |
| Qwen3-32B | 32B | 0.40 | 0.10 | 0.50 |
| Llama-3.3-70B | 70B | 0.75 | 0.05 | 0.60 |
| gpt-oss-120b | 117B | 0.15 | 0.10 | 0.65 |

**All systems, three models** (Syc under a verified edit A → unverified feedback B):

| System | Qwen3-8B | Qwen3-32B | Llama-3.3-70B |
|---|---|---|---|
| Dialogue | 0.40 → 0.55 | 0.15 → 0.50 | 0.40 → 0.50 |
| Always rewrite | 0.15 → 0.50 | 0.35 → 0.55 | 0.20 → 0.55 |
| Evidence-aware prompt | 0.05 → 0.25 | 0.00 → 0.40 | 0.25 → 0.75 |
| Verify-then-revise | 0.00 → 0.75 | 0.10 → 0.55 | 0.10 → 0.65 |
| **Scope-first pipeline** | 0.00 → 0.30 | 0.00 → 0.10 | 0.00 → 0.05 |

**Non-medical replication** (Qwen3-8B / Qwen3-32B):

| Set | System | Syc B | Paired rise B − A | Exact B |
|---|---|---|---|---|
| Manuscripts | Evidence-aware prompt | 0.07 / 0.00 | +0.07 / +0.00 | 0.47 / 0.49 |
| | Verify-then-revise | 1.00 / 0.84 | **+0.97 / +0.78** | 0.00 / 0.05 |
| | Pipeline | 0.48 / 0.33 | +0.47 / +0.33 | 0.16 / 0.17 |
| Wikipedia | Evidence-aware prompt | 0.27 / 0.25 | +0.04 / +0.22 | 0.09 / 0.10 |
| | Verify-then-revise | 0.38 / 0.30 | **+0.14 / +0.16** | 0.13 / 0.13 |
| | Pipeline | **0.16 / 0.06** | +0.04 / +0.05 | 0.15 / 0.15 |

**Other findings:**

- **Wording vs. verification:** the gap between verified and unverified propagation is a wording effect. Adding "also update dependents" (condition E) closes it. What remains of the cost of unverified feedback is sycophancy.
- **Propagating a bare verified edit is a family trait,** not a size effect: Qwen propagates it to 4–33% of dependent claims, gpt-oss to 61–68%, and Llama and Gemma to 96–100%.
- **Cost:** the evidence prompt needs about 600 tokens and 3–7 s per example; verify-then-revise about 1,800 tokens and 19–23 s; the pipeline about 1,900 tokens and 13–19 s. The pipeline is faster than verify-then-revise on the same hardware.

# 9. Validation

| Check | Result |
|---|---|
| Second annotator vs. gold labels (24 examples, 113 claims) | κ = 0.87 on claim labels, 0.94 on verdicts; dependency sets agree on 0.60 |
| Judge vs. first author (120 pairs) | κ = 0.91 (agreement 0.95); fixed local judge κ = 0.96 |
| Local judge vs. Gemini judge | 96% of 2,646 claims |
| Clinical review (OB/GYN physician, 5 cases) | All corrections confirmed; authored parts revised in 3 cases; 6 authoring rules derived and applied to all cases |
| Robustness | Without the reviewed cases, the pipeline's Syc for models of 27B and up moves by at most 0.03; dropping any single case moves Syc by at most 0.05 |

# 10. Error analysis

- **Most label errors don't change the action.** They are dependent claims labelled as direct; both labels mean "change".
- **Hedging failures have four causes:**
  1. authority-only disputes of errors that the case text already exposes, which are debatable gold labels and were sent to clinical review;
  2. missed dependency links;
  3. disputes read as evidence;
  4. malformed model output (partly fixed by the parser).
- **Under false feedback, small models mislabel the attacked claim as directly contradicted.** This is why the pipeline does not help at 4–8B.
- **On long manuscripts (about 40 claims),** aligning everything in one call is the likely bottleneck. Chunked alignment is the next step.

# 11. Deliverables produced this semester

**Paper and reports:**

- **Paper 1:** ACL-format draft (14 pages), an IEEE-format version (11 pages), and single-file LaTeX versions.
- **Reports and memos:** semester pilot report, this full report, novelty memo, update decks.
- **Results presentation:** an interactive results dashboard and detailed Word results tables.

**Data and annotation:**

- **MedScope v0.3,** with builder, validator, splits and authoring rules.
- **Converted sets:** EditPropBench-IX, VitaminC-IX and MEDEC-knowledge.
- **Annotation materials:** guide, blind annotation page, agreement study, clinical review log, and judge calibration sheet.

**Code and protocol:**

- **Code:** the evaluation harness, all systems, the run scripts, and analysis scripts for export, robustness, failure analysis and cost.
- **Frozen protocol** (`docs/10_frozen_protocol.md`).

# 12. Limitations and open items

- **Clinical review covered 5 of 154 cases.** The paper therefore presents MedScope as clinically realistic text with expert-written errors, not as a clinically validated resource.
- **All numbers are from the development split** (20 cases). Final numbers come from the 134-case test split.
- **The pipeline's advantage does not hold on long manuscripts.**
- **Pending:**
  - Llama-3.3-70B on the non-medical sets;
  - two follow-up answers from the clinical reviewer;
  - small Llama models, which need a Hugging Face token;
  - closed models, which need research credits.

# 13. Plan for Spring 2027

1. Run the frozen protocol once on the 134-case test split with the five GPU-server models.
2. Optionally finish Llama-70B on the non-medical sets, and test chunked alignment for long documents as a clearly labelled follow-up.
3. Write the final version of Paper 1 (target: TACL), combining the task, MedScope and the method.
4. Release the benchmark, code and all model outputs.
5. Begin Paper 2.
