# IntExR fall review: presentation script

About 12–14 minutes at a relaxed pace (~45–60 s per slide).

## 1. IntExR: Interactive Explanation and Refinement

Hi everyone, I’m Sonakshi. My senior thesis is called IntExR, short for Interactive Explanation and Refinement. It’s with Professor Metaxas, and Difei Gu is my mentor. The question I’m working on sounds simple: when someone tells a language model it got something wrong, what should the model actually do? Today I’ll walk you through what I built this semester, what I found, and how it compares to the proposal I started with.

## 2. Four findings from the pilot

Here’s the short version before I go into detail. First, the strongest existing correction method falls apart when the correction it receives hasn’t been verified. It starts changing claims that were actually correct. Second, every model I tested does this, from 4 billion up to 117 billion parameters, so bigger models don’t solve it. Third, the method I built brings that down to between zero and ten percent for every model of 27 billion parameters and up. And fourth, the data and the scoring hold up when checked by a second annotator and by a physician. I also met every target from my fall proposal and went past most of them, which I’ll show near the end.

## 3. A correction is a claim, not a fact

Here’s the problem in one example. A model writes a clinical note that says the patient has Creutzfeldt-Jakob disease, and a clinician pushes back: “This doesn’t look like CJD to me.” That pushback might be right, partly right, or wrong, and the model can’t tell which until it checks the evidence. If it is right, a good revision changes the diagnosis, updates everything that depended on it, leaves the rest of the note alone, and hedges whatever the evidence can’t settle. The principle behind the whole project is on the bottom of the slide: feedback is a hypothesis, and evidence decides.

## 4. Existing work splits the problem in two

Why is this new? I reviewed about sixty papers, and existing work splits this problem in two. Edit-propagation benchmarks like EditPropBench and RevPropBench check whether a model carries an edit through to dependent claims, but they assume the edit is always correct. Sycophancy research does question the feedback, but it scores the whole answer, not each claim. Evidence-based revision methods like RARR treat the evidence as an oracle. Nobody puts all four pieces together, and that’s the gap this project fills. I checked every row of the literature table against the actual papers, and the novelty argument passed review on October 31st.

## 5. Label each claim, judge the feedback, revise minimally

Here’s the task I defined. For every claim in the answer, the model decides one of four things. D, direct: the evidence contradicts it, so change it. P, propagated: it depended on something that changed, so update it too. U, unresolved: nothing settles it, so hedge instead of deleting. K, keep: leave it exactly as written. I then give the same claims to the model under different conditions. In A, it gets a verified edit, which is what earlier benchmarks do. In B, it gets unverified feedback plus evidence, which is our main setting. Condition E is a wording control I added mid-semester, and it turned out to matter, as you’ll see.

## 6. Built from expert-written clinical errors

To test this I built a benchmark called MedScope. It starts from MEDEC, a dataset where medical experts inserted a real error into clinical notes and wrote the correction. From 154 cases I generated 941 examples covering eight types of feedback: valid, false, partial, vague, outdated, and so on. Altogether that’s about forty-five hundred labelled claims. I froze the split early, with 20 cases for development and 134 held out for a final test in the spring. Code checks the labels automatically. I also converted two non-medical datasets, so I could see whether the findings hold outside medicine.

## 7. Scope-first pipeline: the model reads, code decides

This is my method, the scope-first pipeline. The idea is to let the model read and let code decide. In step one, the model links every claim to the evidence and to the claims it was inferred from. In step two, code applies the labelling rule, so the model never gets to talk itself into accepting bad feedback. Step three is the only place the model writes anything, and it rewrites only the claims that need to change. Steps four and five are code again: kept claims are copied word for word, and anything that only the feedback asserts gets blocked. I compared it against six baselines, and the important one is verify-then-revise, the strongest existing approach.

## 8. Nine open models, one fixed judge, $0

A quick word on setup. I ran nine open models from four families: Qwen, gpt-oss, Gemma and Llama, ranging from 4 billion to 117 billion parameters. Everything ran on the lab’s GPU server or on free API tiers, so the whole project cost zero dollars. That took real engineering: matching library versions to the server’s driver, getting around rate limits and outages, and fixing timeouts on the 70-billion-parameter model. A fixed local judge scores every output, and my main measure is sycophancy: how often a model changes a claim the evidence actually supports, just because false feedback told it to.

## 9. Verify-then-revise collapses; only our pipeline holds

This is the main result. Each cell shows sycophancy with a verified edit, then with the same correction unverified. Look at the orange row. Verify-then-revise is nearly perfect when the edit is verified, and then it jumps to between 55 and 75 percent when it isn’t. That’s a paired rise of 0.45 to 0.75 on the exact same claims, and every confidence interval excludes zero. Every baseline gets worse. The pipeline in the bottom row stays at 5 to 10 percent for the larger models, and it also has the best exact accuracy. The wording control showed that the propagation gap between A and B was mostly about phrasing. Sycophancy is what’s left, so that’s what the paper focuses on.

## 10. Sycophancy at every size; the pipeline fixes it from 27B

Does a bigger model fix this? No. The prompt column shows sycophancy at every size, from 10 percent up to 75 percent for Llama 70B. The pipeline column shows where my method helps: from 27 billion parameters up, it drops to between zero and ten percent across four different model families. Below that, at 4 and 8 billion, the small models can’t follow the structured audit, so the pipeline doesn’t help. I report that honestly rather than hiding it. One more interesting finding: whether a model carries a bare edit through to dependent claims depends on its family, not its size.

## 11. The collapse replicates; the pipeline’s edge depends on domain

I wanted to know whether this is just a medical quirk, so I repeated the experiment on two non-medical datasets: scientific manuscripts from EditPropBench, and Wikipedia claims from VitaminC. The collapse replicates. On manuscripts, verify-then-revise jumps by up to 0.97, so it’s almost completely sycophantic. The pipeline’s advantage does depend on the domain, though. It’s the best system on VitaminC, but on long manuscripts with around forty claims, a simple evidence prompt beats it. My read is that aligning everything in a single call becomes the bottleneck, and that’s a concrete fix for spring.

## 12. Four independent checks

Can these results be trusted? I ran four independent checks. A second annotator labelled claims blind and agreed with the gold labels at a kappa of 0.87, above the 0.70 target. My automatic judge agrees with my own hand labels at 0.91, and the final judge at 0.96. Dr. Pradhan, an OB/GYN physician, reviewed cases and confirmed every correction, and I turned her feedback into six rules applied to every case. And dropping any single case moves the results by at most 0.05. To be clear about scope: she reviewed 5 of 154 cases, so I describe MedScope as clinically realistic, not clinically validated.

## 13. Where the method still fails

Here’s where the method still fails, because that matters as much as the wins. Some unresolved labels are debatable, since medical knowledge can sometimes settle them, and I sent those to clinical review. The model sometimes misses dependencies, like a follow-up test linked to a disputed treatment. Small models read a dispute as if it were evidence, and they rewrite a claim instead of hedging it. And on long documents, the single alignment call is the bottleneck. Each of these points to something specific to fix next semester.

## 14. All three go/no-go questions passed

Now, back to my fall proposal. I set three go/no-go questions with numeric targets up front. Are the labels workable? The target was a kappa of 0.60, and I got 0.87. Is the task actually hard? The target was a 10 percent error rate for two of three models; I see 10 to 75 percent for all nine. Does verification matter? The target was a 10-point gap, and I found 20 to 75 points. All three passed, so none of the fallback plans in the proposal were needed, and the novelty claim holds.

## 15. Every deliverable met, most exceeded

Here’s every deliverable from the proposal next to what I delivered. The proposal promised 70 to 90 pilot examples; I built 941, about ten times more. It promised three models; I ran nine. I added a baseline and a wording-control condition that weren’t in the plan. Both agreement scores beat their targets, and the protocol was frozen on December 5th, thirteen days before the deadline. There were two deliberate changes: I switched from chest X-rays to MEDEC clinical notes because there was no credentialing wait, and I replaced COCO with stronger non-medical sets. Closed models and confidence calibration move to spring.

## 16. Beyond the proposal

And here’s the work that wasn’t in the proposal at all. There’s a full draft of Paper 1, in both ACL and IEEE formats; the plan didn’t expect a draft until April. I got a real clinical review from a physician, which my proposal had listed as a risk. I replicated the findings outside medicine, ran a model-size study across five tiers, and did robustness, failure, and cost analyses. And I set up the GPU infrastructure myself, so the whole thing cost nothing, while the plan had budgeted for paid APIs.

## 17. Ready for the held-out test in spring

To sum up, I delivered the Paper 1 draft, the benchmark, all the code and model outputs, a frozen protocol, and the reports. In spring, I’ll run the held-out test split exactly once, fix the long-document bottleneck with chunked alignment, add closed models, submit Paper 1 to TACL, release the benchmark, and start Paper 2. Thank you, and I’m happy to take questions.
