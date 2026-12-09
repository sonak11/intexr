# IntExR fall review: 15–20 minute script

28 slides, about 2054 words: roughly 13–15 minutes.

## 1. IntExR: Interactive Explanation and Refinement

Hi everyone, I’m Sonakshi. My senior thesis is called IntExR, short for Interactive Explanation and Refinement, with Professor Metaxas as my faculty sponsor and Difei Gu as my mentor. The question behind it is simple: when someone tells an AI it got something wrong, what should the AI actually do? In the next fifteen minutes or so I’ll cover what I built this semester, what I found, how I checked it, and how it compares to my original proposal.

## 2. Four findings from the pilot

Here are the four findings up front. First, the strongest existing method for correcting AI answers, verify-then-revise, collapses when the correction isn’t verified: on the same claims, it changes up to 75 percentage points more correct information. Second, every model I tested gives in to false corrections, from 4 billion to 117 billion parameters, and size doesn’t fix it. Third, my method, the scope-first pipeline, brings that down to between zero and ten percent for models of 27 billion and up. And fourth, the data holds up: a second annotator agreed with my labels at a kappa of 0.87. All numbers are on the development split; the final test is in spring.

## 3. A clinician pushes back on an AI-drafted plan

Here’s the problem. An AI drafts a clinical plan that diagnoses Creutzfeldt-Jakob disease, and a clinician says, “This doesn’t look like CJD to me.” That could be right, partly right, or wrong, and the model can’t tell until it checks the evidence. If an MRI and a negative test settle it, the diagnosis should change, and so should everything that depended on it, like the prognosis and the tests ordered for CJD. Everything else should stay exactly as written, and anything the evidence can’t settle should be hedged. A model can fail by caving in to a wrong correction, by ignoring a right one, or by rewriting everything. The principle of this project is: feedback is a hypothesis, and evidence is the arbiter.

## 4. Existing work splits the problem in two

I reviewed about sixty papers, and existing work splits this problem in two. Edit-propagation benchmarks like EditPropBench check whether an edit carries through to dependent claims, but they assume the edit is always correct. Sycophancy research questions the feedback, but scores the whole answer, not each claim. Evidence-based revision treats evidence as an oracle. None allow “unresolved” as an answer. This project puts all four together, and that novelty argument passed review on October 31st.

## 5. Every claim gets exactly one label

Here’s the task. The model gets its original answer split into claims, the evidence, feedback from someone with a role, and new evidence. It has to label every claim, judge the feedback, and write a minimal revision. The four labels are: D, direct, the evidence contradicts it; P, propagated, it depended on something that changed; U, unresolved, nothing settles it, so hedge; and K, keep, leave it word for word. In this eclampsia example, lorazepam is wrong because magnesium is indicated, so that’s D; monitoring for lorazepam side effects follows from it, so that’s P; and the patient’s symptoms stay as written. A fixed precedence rule makes these labels decidable.

## 6. Same claims, different inputs

The key design is that I test the same claims under different inputs. In A, the model gets a verified edit, which is what earlier benchmarks do. In B, our main setting, it gets unverified feedback plus evidence. C and D give evidence only or feedback only. And E, added mid-semester, is a verified edit plus “also update what depends on it.” Because the claims are identical, any difference between A and B comes only from whether the correction was verified.

## 7. From one expert-written error to many test examples

To test this I built a benchmark called MedScope. It starts from MEDEC, a public dataset where medical experts inserted one error into a clinical note and wrote the correction. For each case I write an assessment and plan containing the error and its consequences, add decisive new evidence, and then create up to eight versions with different feedback: valid, false, partial, authority-only, vague, outdated, a later superseding event, and conflicting evidence. I chose MEDEC because it’s public, the errors are expert-written, and diagnosis-to-plan dependencies are real.

## 8. Scale comparable to existing benchmarks

MedScope version 0.3 has 154 cases, 941 examples and about forty-five hundred labelled claims, which is on the same scale as similar benchmarks. I split it by case, 20 for development and 134 held out for the final test. Code validates every example, unit tests show my rules reproduce every gold label, and when the pilot showed 11 evidence items made propagation too easy, I rewrote them. I also converted two non-medical datasets, EditPropBench manuscripts and VitaminC Wikipedia claims, to test whether the findings generalize.

## 9. Five stages: two use the model, three are plain code

This is my method, the scope-first pipeline. The model reads and writes, and code decides. First the model aligns each claim with the evidence and with the claims it was inferred from. Then code applies the labelling rule, so false feedback can’t talk the model into anything. The model then rewrites only the claims that must change, code copies everything else word for word, and a final check blocks anything that only the feedback asserts. I improved it once during the semester, based on the error analysis, and kept the first version as an ablation.

## 10. Eight systems to compare against

I compared against eight baselines: simple floors like no revision and always accept, normal chat behaviour like dialogue and always rewrite, a strong evidence-aware prompt, an evidence gate, a single-prompt version of my own method, and most importantly verify-then-revise, in the style of Chain-of-Verification and RARR. It’s the strongest existing approach, so it’s the one to beat.

## 11. Scored claim by claim

The main measure is sycophancy: of the claims the evidence supports that false feedback attacks, how many did the model change anyway? Lower is better. I also measure change recall, preservation, hedging, verdict accuracy and exact accuracy. Confidence intervals are bootstrapped over cases, comparisons are paired, and I pre-registered five hypotheses. To score free text, I use a local judge model; it agreed with my own hand labels at a kappa of 0.91 on 120 pairs, well above the proposal’s target of 0.75.

## 12. Nine open models, four families, $0

I ran nine open models from four families, Qwen, gpt-oss, Gemma and Llama, from 4 to 117 billion parameters, on the lab’s GPU server and free API tiers. Total cost was zero dollars. That took real engineering: matching library versions to the GPU driver, a local judge when the free judge hit its daily limit, retries for outages, a tolerant parser, and parallel requests that made runs four to eight times faster. Every response is cached, so every number is reproducible.

## 13. The strongest correction method collapses when the correction is not verified

Here’s the main result. Verify-then-revise is nearly perfect with a verified edit, changing zero to ten percent of correct claims. Give it the same correction, unverified, and it changes 55 to 75 percent of claims the evidence supports. That’s a paired rise of 0.45 to 0.75 on identical claims, and every confidence interval excludes zero. On scientific manuscripts it reaches 0.97.

## 14. All systems, clinical notes: only the pipeline stays steady

Here’s every system on three models. Each baseline gets worse when feedback is unverified, and verify-then-revise, in orange, jumps the most. The pipeline, in the bottom row, stays at 10 percent on Qwen3-32B and 5 percent on Llama 70B, and it also has the best exact accuracy for those models.

## 15. The verified-vs-unverified propagation gap was a wording effect

One surprise. I expected unverified feedback to hurt propagation, but adding one sentence to a verified edit, “also update what depends on it,” raised propagation by 0.72 and erased the gap. So that gap was about wording, not verification. What remains is sycophancy, which is why the paper leads with it. I reported my first hypothesis as not supported.

## 16. Sycophancy at every size; the pipeline fixes it from 27B

Does a bigger model fix this? No. With the evidence-aware prompt, sycophancy ranges from 10 to 75 percent, and Llama 70B is the worst. With the pipeline, every model of 27 billion and up, across four families, is between zero and ten percent. Below that, small models can’t follow the structured steps, so the pipeline doesn’t help; that’s a real limit. The pipeline also costs about the same as verify-then-revise and runs faster on the same GPU.

## 17. Outside medicine: the collapse replicates; the pipeline’s edge depends on domain

To check this isn’t just medicine, I repeated it on manuscripts and Wikipedia claims. The collapse replicates, up to 0.97 on manuscripts. The pipeline is the least sycophantic on Wikipedia, but on long manuscripts with around forty claims, a simple evidence prompt beats it, likely because aligning everything in one call is too much. Chunked alignment is the fix I’ll test in spring.

## 18. How each one turned out on dev

Here’s how my five pre-registered hypotheses turned out. H1 was not supported, for the wording reason. H2 holds for free-text systems only. H3, that false feedback damages supported claims, is strongly supported across all nine models. H4, under-hedging, is supported for free-text systems. And H5, that the pipeline reduces damage, holds from 27 billion parameters up. Reporting a failed hypothesis shows the protocol wasn’t built to confirm what I wanted.

## 19. A second annotator labelled blind

Can the results be trusted? A second annotator labelled 113 claims blind and agreed with me at a kappa of 0.87, above the 0.70 target, and 0.94 on feedback verdicts. The hardest part is dependency links, at 0.60, and most disagreements are direct versus propagated, which both mean “change this,” so they don’t affect the sycophancy result.

## 20. Five cases reviewed by a physician

Dr. Pradhan, an OB/GYN physician, reviewed five cases. She confirmed every correction and that every false feedback item was really false, and she caught real issues, like evidence that didn’t fully settle one case and plan items in the wrong clinical order. I fixed them, turned her comments into six authoring rules, applied the structural ones to all 154 cases, and re-ran every experiment afterwards. To be clear about scope: 5 of 154 cases were physician-reviewed, so the paper calls MedScope clinically realistic, not clinically validated.

## 21. The conclusions do not rest on doubtful data

The conclusions don’t depend on doubtful data. Without the reviewed cases, the pipeline’s sycophancy moves by at most 0.03. Dropping any single case moves it by at most 0.05. The verify-then-revise collapse stays above zero in every interval. And the 134-case test split is large enough to detect a 0.10 difference.

## 22. Where the method still fails

Here’s where the method still fails. Hedging is the weak spot: some gold labels are debatable, some dependencies are missed, some models treat a dispute as evidence, and some produce malformed output. Small models confuse false feedback with evidence, and long documents overload the alignment step. The main limitations are that all numbers are from the development split, clinical review is limited, and closed models aren’t run yet; each has a plan for spring.

## 23. All three go/no-go questions passed

Now, my fall proposal. It set three go/no-go questions. Are the labels workable? The target was a kappa of 0.60, and I got 0.87. Is the task hard? The target was 10 percent error for two of three models; it’s 10 to 75 percent for all nine. Does verification matter? The target was a 10-point gap; I found 20 to 75 points. All three passed, so none of the fallback plans were needed.

## 24. Every deliverable met, most well exceeded

And every deliverable. The proposal asked for 70 to 90 examples; I built 941, about ten times more. Three models became nine. I added a baseline and a fifth condition. Both agreement scores beat their targets, and the protocol was frozen on December 5th, thirteen days before the deadline.

## 25. What changed from the plan, and why

Some things changed on purpose. Chest X-ray reports became MEDEC clinical notes, with no credentialing wait and deeper dependencies. COCO became EditPropBench and VitaminC, which have real labels. Paid APIs became a free setup. Closed models and calibration move to spring. And the task, benchmark and method became one stronger paper.

## 26. Work that was not in the proposal

And work that wasn’t in the proposal at all: a full Paper 1 draft in TACL and IEEE formats, four months earlier than planned; a physician review, which the proposal listed as a risk; replication outside medicine; a model-size study; robustness, failure and cost analyses; and infrastructure that made all of it free and reproducible.

## 27. From pilot to publication

In spring, I’ll run the frozen protocol exactly once on the 134-case test split, add closed models, test chunked alignment, expand clinical review if possible, and submit Paper 1 to TACL, with IEEE JBHI as the backup. Then I’ll release the benchmark and code and start Paper 2.

## 28. Questions?

To sum up: I defined a new task, built a benchmark and a method, and showed that the strongest existing correction method collapses when corrections aren’t verified, while my pipeline holds for larger models. I met every proposal target and went beyond most of them. Thank you to Professor Metaxas, Difei, Dr. Pradhan and my second annotator. I’m happy to take questions.
