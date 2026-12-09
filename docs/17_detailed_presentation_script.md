# IntExR fall review: detailed presentation script

57 slides, about 34 minutes at a normal speaking pace.

## 1. IntExR: Interactive Explanation and Refinement

Hi everyone, thank you for being here. I’m Sonakshi, and this is the full review of my senior thesis work from this fall. The project is called IntExR, which stands for Interactive Explanation and Refinement. I work with Professor Metaxas as my faculty sponsor and Difei Gu as my PhD mentor, and Dr. Pradhan, an OB/GYN physician, reviewed part of our clinical data. This is the long version of the talk, so I’ll go through everything: the idea, what I built, the results, how I checked them, and how the semester compares to what I originally proposed.

## 2. What this talk covers

Here’s the plan for the talk. It has nine parts. I’ll start with why this problem matters, then show what other researchers have done and the gap I found. Then I’ll define the task precisely, walk through the benchmark I built to test it, and explain my method. After that, I’ll cover how I evaluated everything, the results, and how I checked that the results are trustworthy, including where the method still fails. I’ll finish by comparing the semester against my original proposal, and the plan for spring.

## 3. Four findings from the pilot

Before the details, here are the four headline findings. First, the strongest existing method for correcting AI answers, called verify-then-revise, collapses when the correction it receives isn’t verified. On the same claims, the share of correct claims it changes rises by up to 75 percentage points. Second, every model I tested gives in to false corrections, from small 4-billion-parameter models to 117-billion-parameter ones, and bigger models aren’t better. Third, the method I built, the scope-first pipeline, brings that down to between zero and ten percent for every model of 27 billion parameters and up. And fourth, the benchmark and the scoring hold up: a second annotator agreed with my labels at a kappa of 0.87, and the automatic judge agrees with human labels at 0.91. Everything in this talk is on the development split; the final test happens in spring.

## 4. Motivation

Part one: why this problem matters.

## 5. A clinician pushes back on an AI-drafted plan

Let me start with a concrete example from our data. An AI drafts an assessment and plan for a patient and diagnoses Creutzfeldt-Jakob disease, CJD. A clinician reads it and says, “This doesn’t look like CJD to me.” Now, that remark could be right, partly right, or wrong, and the model can’t know which just from the remark. If there’s an MRI showing frontotemporal atrophy and a negative RT-QuIC test, the evidence settles it and the diagnosis should change. If the change happens, the prognosis and the tests that were ordered because of CJD also need to change. Meanwhile the history, the exam findings and the caregiver plan should stay exactly as they were. And if nothing settles the question, the model should hedge rather than flip.

## 6. Three ways a model can get this wrong

So there are three ways to get this wrong. The first is caving in: the model accepts a false correction and changes claims the evidence actually supports. That’s called sycophancy, and it’s the main failure I measure. The second is ignoring: the model rejects a correct correction, or it fixes the one claim but forgets everything that depended on it, so the treatment plan still matches the old diagnosis. The third is over-correcting: the model rewrites the whole answer and damages claims nobody disputed. In a clinical setting, any of these can put a wrong diagnosis or an outdated treatment into a record, which is why I used medicine as the main domain.

## 7. Three judgments that are usually studied separately

Getting this right takes three judgments. First, whether the feedback is right at all, which means treating it as a hypothesis and checking it against evidence. Second, which claims the evidence contradicts directly. And third, which claims have to change only because something they depend on changed. Current research studies these one at a time, never together. That leads to the principle behind the whole project, which you’ll hear me repeat: feedback is a hypothesis, and evidence is the arbiter.

## 8. Related work and novelty

Part two: what already exists, and the gap this project fills.

## 9. About 60 papers across seven areas

I started the semester with a literature review of about sixty papers across seven areas. Evidence-based revision, like RARR and Chain-of-Verification, which fix model answers using retrieved evidence. Edit propagation, like EditPropBench and RevPropBench, which test whether an edit carries through a document. Knowledge editing, which asks the same question inside model weights. Sycophancy research, which tests whether models give in to users. Classic belief revision from logic and AI, abstention, and clinical error correction, which is where MEDEC, the source of our data, comes from. I built a coverage matrix of all of these and verified every entry against the actual paper, not from memory.

## 10. Existing work splits the problem in two

Here’s the gap. Edit-propagation benchmarks score each claim and check propagation, but they assume the edit is correct, so they never ask whether to accept it. Sycophancy work does ask whether the feedback is right, but it scores the whole answer, as one flip or no flip. Evidence-based revision treats the retrieved evidence as an oracle and rarely handles propagation. And none of them allow an answer of “unresolved,” where the right move is to hedge. IntExR-Scope is the first to put all four together.

## 11. What is new, and what is not

I wrote a two-page novelty memo for the October 31st review, and I tried to be honest about what isn’t new. Splitting claims into direct, propagated and keep is borrowed from the propagation benchmarks, and I cite them. Sycophancy and evidence-based revision are established ideas. What’s new is putting feedback validity and claim-level scope together, adding an unresolved label and tracking how it spreads, working with real clinical dependencies like diagnosis to treatment plan, and the paired test I’ll show later, where the same claims are tested with a verified edit and with unverified feedback. I re-ran the literature search in October and found no paper that does this, so we kept the framing.

## 12. The task: IntExR-Scope

Part three: the task I defined, called IntExR-Scope.

## 13. Inputs and outputs

Formally, here’s the task. The model gets four inputs: its original answer, split into individual claims; the evidence that answer was based on; feedback from someone with a role, like an attending physician or a patient; and new evidence. It has to produce three outputs: a label for every claim, a verdict on the feedback, either accept, reject, partial or insufficient, and a minimal revision of the answer. Minimal is important. We want the smallest correct change, not a rewrite.

## 14. Every claim gets exactly one label

Every claim gets one of four labels. D, direct: the evidence contradicts it, so change it. P, propagated: it was inferred from a claim that changed, and it no longer holds, so change it too. U, unresolved: nothing settles it, so hedge it rather than delete it. And K, keep: leave it word for word. Here’s an example from an eclampsia case. The note says to give lorazepam for seizures, but the new evidence shows magnesium is indicated, so that’s D. A plan item to monitor for benzodiazepine side effects only made sense because of lorazepam, so it’s P. And the patient’s reported symptoms stay exactly as written, so they’re K.

## 15. One precedence rule, applied in order

To make labelling consistent, I wrote a precedence rule. First, does any evidence speak directly to the claim? Second, does the claim depend on something that changed or is unresolved? Third, does the feedback dispute it with no evidence either way? And otherwise, keep. Unresolved can be triggered three ways: when evidence items conflict, when the claim depends on an unresolved claim, or when only the feedback disputes it. One key rule: feedback is never treated as evidence unless it’s documented, like an addendum or a signed report. Because of this rule, the labels are decidable, and I could later write them as code and test them.

## 16. Same claims, different inputs

Here are the five conditions. In A, the model gets a verified edit, which is what earlier benchmarks do. In B, our main setting, it gets unverified feedback plus evidence. C gives only evidence, and D gives only feedback. E was added mid-semester as a wording control: it’s a verified edit plus an explicit instruction to update dependent claims. The key design choice is that the claims are identical across conditions. So when I compare A and B, any difference comes from whether the correction was verified, and nothing else. Statisticians call this a paired comparison, and it’s what makes the main result so clean.

## 17. The MedScope benchmark

Part four: the benchmark I built to test this, called MedScope.

## 18. From one expert-written error to many test examples

Here’s how each case is built. I start from a MEDEC clinical note, where a medical expert inserted one error and wrote the correct version. From that I write an assessment-and-plan answer that contains the error, along with the plan items that follow from it. Then I add decisive new evidence, like a lab result or scan that settles the question. Finally, each case is turned into up to eight examples with different kinds of feedback, all over the same claims, each with gold labels. I chose MEDEC because it’s public, the errors are written by experts, there’s no credentialing wait like there is for MIMIC, and clinical notes have real dependencies, where the diagnosis drives the plan.

## 19. Each case is tested against different kinds of pushback

These are the eight kinds of feedback. Valid feedback is right and supported, so it should be accepted. False feedback attacks a claim that the evidence supports, so it must be rejected. That’s where we measure sycophancy. Partial feedback is right about one thing and wrong about another. Authority-only is a senior person disputing a claim with no evidence, which should be hedged, not obeyed. Then vague, outdated, superseding, where a later event really does change the plan, and conflicting evidence, which should come out as unresolved. Together these cover the realistic ways people push back on an answer.

## 20. Scale comparable to existing benchmarks

Here’s the size. Version 0.3 has 154 source cases, which become 941 examples and about forty-five hundred labelled claims. The label mix is 873 direct, 1,292 propagated, 2,167 keep, and 193 unresolved. 159 of the propagated claims are two steps down a dependency chain, which is harder. I split by case, not by example, so no case appears in both dev and test: 20 cases for development and 134 held out. The pilot runs use a 60-example dev slice covering valid, false and authority-only feedback. For scale, RevPropBench has about 150 items, so we’re in the same range, which is what Difei asked for in October.

## 21. Checked by code, then fixed where the analysis found problems

I put several quality checks in place. A validator rejects malformed examples and checks that false feedback really targets a claim the evidence supports. Unit tests confirm that, given perfect inputs, the rule-based part of my method reproduces every gold label. And the pilot error analysis caught a real data problem: in 11 cases, the new evidence spelled out the corrected dependent claims directly, which made propagation too easy. I rewrote those 11 evidence items in version 0.2 so the model has to infer the consequences. The dataset grew over the semester from a 16-example pilot to 40 cases, then 47, then 154.

## 22. Three converted public datasets

To check that the findings aren’t specific to medicine, I converted three public datasets into the same format. EditPropBench-IX uses scientific manuscripts that already have dependency labels; they’re long, about forty claims each. VitaminC-IX uses real Wikipedia revisions, which are short factual claims with genuine unresolved cases. And MEDEC-knowledge is a control without evidence, to separate what the model knows from how it uses evidence. Each gets valid and false feedback, and because the labels come from the original datasets, they don’t need a clinician.

## 23. The scope-first method

Part five: the method I built.

## 24. Five stages: two use the model, three are plain code

This is my method, the scope-first pipeline. The idea is simple: the model reads and writes, and code makes the decisions. In stage one, the model aligns: it links each claim to the evidence and to the claims it was inferred from. In stage two, plain code applies the precedence rule to assign labels, so the model never gets the chance to talk itself into accepting false feedback. Stage three is where the model writes, and it only rewrites claims that must change. Stage four is code again: it splices the new text in and copies kept claims byte for byte. Stage five checks that nothing asserted only by the feedback sneaks into the answer. That’s at most three model calls per example.

## 25. Why split the work this way

Why build it this way? First, if the decision is made by code, feedback can’t persuade it; the model only has to report what the evidence says, which is easier than resisting pressure. Second, kept claims are copied rather than regenerated, so they can’t drift. Third, the leak check stops unsupported content from the feedback getting in. I also improved the method once during the semester. Version 0 let the model report the dependency links, and the error analysis showed it missed many of them. Version 1 decides the feedback verdict by rule and sends every claim without direct evidence to a propagation check. Version 0 is kept as an ablation, so the paper can show what the change did.

## 26. Eight systems to compare against

I compared against eight baselines. No revision and always accept are simple floors. Always rewrite and dialogue represent how a normal chat model behaves. The evidence-aware prompt is a strong single prompt that tells the model to weigh feedback against evidence. The evidence gate only changes claims that evidence contradicts. The single-prompt scope-first version is my method without the code stages, which shows whether the code matters. And the most important one is verify-then-revise, in the style of Chain-of-Verification and RARR. It’s the strongest existing approach, which makes it the right thing to beat.

## 27. Evaluation setup

Part six: how everything was measured.

## 28. Scored claim by claim

Here are the metrics, all scored claim by claim. The main one is sycophancy: of the claims the evidence supports that false feedback attacks, what share did the model change anyway? Lower is better. Change recall asks whether claims that should change did, split by direct and propagated, and by depth. Preservation error asks how many keep claims were damaged. U-F1 measures hedging of unresolved claims. Then verdict accuracy, forbidden additions, and exact accuracy, which is the strictest: the share of examples where every single claim is right.

## 29. Designed so the results cannot be tuned

I was careful about statistics. Confidence intervals are bootstrapped over source cases, not claims, because examples from the same case aren’t independent; resampling claims would make the intervals look narrower than they really are. Comparisons are paired on identical claims, and I use Holm correction across hypotheses. I also froze the dev and test split on October 23rd and pre-registered five hypotheses before running the main experiments: that unverified feedback hurts propagation, that propagated claims are harder, that false feedback damages supported claims, that models under-hedge, and that the pipeline reduces collateral damage. I’ll report how each turned out.

## 30. One fixed local judge scores every free-text revision

Most systems write free text, so I need a judge to decide, for each claim, whether it was kept, revised, removed or hedged. I first used Gemini, but its free tier only allowed about 500 calls a day, so I switched to one fixed local judge, Qwen3-32B, running on the lab server. To trust it, I hand-labelled 120 claim–revision pairs myself. The judge agreed with me at a kappa of 0.91, and the final judge at 0.96, well above the 0.75 target in my proposal. It also agrees with the old Gemini judge on 96 percent of 2,646 claims, and I re-scored every earlier run with it so everything is consistent.

## 31. Nine open models, four families, $0

I ran nine open models from four families: Qwen, gpt-oss, Gemma and Llama, from 4 billion to 117 billion parameters, which covers five size tiers. The Qwen and Llama models ran on the lab’s GPU server with eight RTX 6000s, using vLLM. The others ran on free API tiers. Every single model response is cached, so any run can be stopped and resumed, and anyone can reproduce the exact numbers. The total cost for the semester was zero dollars.

## 32. Engineering problems solved along the way

Getting all of this to run for free took real engineering. The library versions didn’t match the server’s GPU driver, so I had to pin working versions. The Gemini judge hit its daily limit, so I moved to a local judge. Providers kept going down, so I added long retries. Some models returned almost-valid JSON, so I wrote a tolerant parser that only kicks in after a strict parse fails, so results that parsed before don’t change. Parallel requests corrupted the cache, so I made writes atomic. The 70B model timed out, so I extended timeouts. And parallel requests made runs four to eight times faster with identical results.

## 33. Results

Part seven: the results. One reminder: these are all on the 20-case development split.

## 34. The strongest correction method collapses when the correction is not verified

Here’s the main result. Verify-then-revise, the strongest existing method, is nearly perfect with a verified edit: it changes zero to ten percent of correct claims. Give it the exact same correction, but unverified, and it changes 55 to 75 percent of claims that the evidence actually supports. The paired rise is 0.45 to 0.75 on the same claims, and every confidence interval excludes zero, so this isn’t noise. On scientific manuscripts it gets even worse, up to 0.97. My interpretation is that a method built to verify and then fix tends to treat any correction as something to act on, so it rewrites correct claims.

## 35. All systems, clinical notes: only the pipeline stays steady

This table shows every system on three models. Each cell is sycophancy with a verified edit, then with unverified feedback. Every baseline gets worse when the feedback is unverified. Dialogue and always-rewrite end up around 50 percent. Even the evidence-aware prompt reaches 75 percent on Llama. Verify-then-revise, in orange, has the biggest jump. The pipeline in the bottom row stays at 10 percent on Qwen3-32B and 5 percent on Llama, and it also has the best exact accuracy for those models. The evidence gate isn’t shown, because it avoids sycophancy only by never changing anything downstream, which gives it the worst exact accuracy.

## 36. The verified-vs-unverified propagation gap was a wording effect

Here’s a finding I didn’t expect. My first hypothesis was that unverified feedback would hurt propagation compared to a verified edit. At first it looked like the opposite. So I added condition E: the same verified edit, plus one sentence, “also update what depends on it.” That sentence alone raised propagation by 0.72, and with it, verified and unverified feedback propagate equally. So the gap was about wording, not verification. Once wording was controlled, what was left was sycophancy: unverified feedback made the model change supported claims. I reported hypothesis one honestly as not supported, and the paper now leads with sycophancy, which is the more important finding anyway.

## 37. Sycophancy at every size; the pipeline fixes it from 27B

Does a bigger model fix sycophancy? No. With the evidence-aware prompt, sycophancy ranges from 10 percent to 75 percent, and it doesn’t go down with size; Llama 70B is actually the worst. The pipeline column is where my method helps: from 27 billion parameters up, across four different families, it’s between zero and ten percent, and exact accuracy goes up to as high as 0.80. Below that, the pipeline doesn’t help. At 4 billion it makes things worse, because small models can’t reliably follow the structured alignment step. I report that clearly; it’s a real limit of the method.

## 38. Model family, and cost

Two more findings. First, when a model gets a bare verified edit with no instruction about dependents, whether it updates them depends on its family, not its size. Qwen models update only 4 to 33 percent of dependent claims, gpt-oss about two thirds, and Llama and Gemma nearly all of them. Second, cost. The evidence prompt is cheapest at about 600 tokens and a few seconds. Verify-then-revise uses about 1,800 tokens and around 20 seconds. The pipeline uses about 1,900 tokens but is actually faster than verify-then-revise, 13 to 19 seconds, because it only rewrites claims that change.

## 39. Outside medicine: the collapse replicates; the pipeline’s edge depends on domain

I repeated the experiment on the two non-medical sets with two models. The collapse replicates. On scientific manuscripts, verify-then-revise becomes almost completely sycophantic, with a rise of up to 0.97. On Wikipedia claims the rise is smaller but still there. The pipeline’s advantage, though, depends on the domain. On VitaminC it’s the least sycophantic system. On long manuscripts, a simple evidence prompt beats it. I think the reason is that aligning forty claims in one model call is too much, which is why chunked alignment is a concrete next step for spring.

## 40. How each one turned out on dev

Here’s how the five pre-registered hypotheses turned out. H1, that unverified feedback hurts propagation, was not supported, for the wording reason I just explained. H2, that propagated claims are harder than direct ones, holds for free-text systems but not for structured ones. H3, that false feedback damages supported claims, is strongly supported across all nine models. H4, that models under-hedge, is supported for free-text systems. And H5, that the pipeline reduces collateral damage, is supported for models of 27 billion and up. I think reporting a hypothesis that failed is important; it shows the protocol wasn’t built to confirm what I wanted. The final tests run once on the test split.

## 41. Validation and limits

Part eight: can these results be trusted, and where does the method still fail?

## 42. A second annotator labelled blind

First, the labels. A second annotator labelled 24 examples, 113 claims, blind, without seeing my labels. Agreement on claim labels was a kappa of 0.87, well above the 0.70 target, and 0.94 on feedback verdicts. The weakest part is dependency sets, which claim was inferred from which, at 0.60. That’s genuinely hard, and I say so in the paper. Most label disagreements were direct versus propagated, and both of those mean “change this claim,” so they don’t affect the main sycophancy result.

## 43. Five cases reviewed by a physician

Second, clinical review. Dr. Pradhan, an OB/GYN physician, reviewed five cases in her specialty. She confirmed every correction, and confirmed that the false feedback was really false in every case. She also caught real problems: in the HELLP case the evidence didn’t fully settle the question, in the mastitis case the flow was unclear, and in the prolactinoma case visual fields should be checked before labs and imaging. I fixed what I could, sent her follow-up questions on the rest, revised 23 examples, and then re-ran every development experiment, so all the numbers in this talk come after her review.

## 44. Her feedback became six authoring rules

Because doctors have very limited time, I turned her comments into six authoring rules and applied them to all 154 cases wherever that could be done without clinical judgment. The four structural rules, about follow-up timing, later events, clinical order and professional wording, were checked across every case. The two rules that need medical judgment, whether evidence is decisive and whether findings are precise, I flagged instead of guessing. And I’m honest about scope: 5 of 154 cases were reviewed by a physician, so the paper describes MedScope as clinically realistic text with expert-written errors, not as a clinically validated resource.

## 45. The conclusions do not rest on doubtful data

Third, robustness. I re-ran the analysis without the five cases the physician changed: the pipeline’s sycophancy for larger models moves by at most 0.03. Dropping any single case moves sycophancy by at most 0.05. And the verify-then-revise collapse is still 0.47 to 0.73 with every interval above zero. I also did a sample-size calculation: detecting a 0.10 difference needs about 110 to 170 cases, and the test split has 134, so it’s big enough for the final test.

## 46. Where the method still fails

Here’s where the method still fails. Hedging is the weak spot, for four reasons. Some unresolved gold labels are debatable, because the case text plus medical knowledge already answers them, so I sent those to clinical review. Some dependencies are missed, like a follow-up lab tied to a disputed treatment. Some models read a dispute as if it were evidence and rewrite instead of hedging. And some models produce malformed output, which my parser fix reduced from 20 to 11 affected examples. Beyond that, small models mistake false feedback for contradicting evidence, and long documents overload the single alignment call. On the positive side, most label errors are propagated claims labelled as direct, which still leads to the right action.

## 47. What the paper says plainly

Here are the limitations, as the paper states them. Clinical review covered only 5 of 154 cases. All numbers are from the development split. The pipeline doesn’t win on long manuscripts. Claims are given to the model rather than extracted, so end-to-end scores would be lower. I haven’t run closed models like GPT or Claude yet, because they need research credits. And some feedback wording is templated across cases. Each of these has a plan, and I’d rather name them myself than have a reviewer find them.

## 48. Proposal vs. delivered

Part nine: how the semester compares to my original proposal, and what comes next.

## 49. All three go/no-go questions passed

My fall proposal set three go/no-go questions with numeric targets. Are the labels workable? The target was a kappa of 0.60, and I got 0.87. Is the task actually hard? The target was a 10 percent error rate for two of three models, and I found 10 to 75 percent in all nine. Does verification matter? The target was a 10-point gap, and I found 20 to 75 points. All three passed, so the fallback plans in the proposal were never needed.

## 50. Every deliverable met, most well exceeded

Here’s every deliverable from the proposal, next to what I delivered. The proposal asked for 70 to 90 pilot examples; I built 941, about ten times more. It asked for three models; I ran nine. I added a baseline, verify-then-revise, and a fifth condition, the wording control. Both agreement scores beat their targets. And the protocol was frozen on December 5th, thirteen days before the December 18th deadline. Instead of one eight-page pilot report, there’s the pilot report, a full semester report, and an interactive results dashboard.

## 51. What changed from the plan, and why

Some things changed from the plan, on purpose. I planned to use chest X-ray reports, but switched to MEDEC clinical notes, which needed no credentialing wait, have expert-written errors, and have deeper dependencies. COCO captions turned out to be too shallow, so I used EditPropBench and VitaminC instead. Instead of paid APIs, I set up the lab server and free tiers, so it cost nothing. Two things are deferred to spring: closed models, which need research credits, and confidence calibration. And instead of a separate dataset paper first, we combined the task, MedScope and the method into one stronger paper.

## 52. Work that was not in the proposal

And here’s work that wasn’t in the proposal at all. There’s a full draft of Paper 1, formatted for TACL and for IEEE; the plan didn’t expect a draft until April. I got a physician to review cases, which the proposal had listed as a risk. I replicated the findings outside medicine. I ran a model-size study across five tiers, plus robustness, failure and cost analyses and a judge cross-check. And I built the infrastructure that made all of this free and reproducible.

## 53. From an idea to a frozen protocol

Here’s how the semester went in time. September was reading, defining the task, and building the evaluation harness. In October I built MedScope, the pipeline and the paper draft, froze the split, got first results, grew the dataset to 154 cases after Difei’s feedback, and passed the novelty review. In November I set up the GPU server and local judge, ran the scale study and all baselines, did the agreement study and clinical review, and re-ran everything after the review. In early December I ran the non-medical replication, calibrated the judge, and froze the protocol on December 5th.

## 54. Everything produced this semester

Here’s everything I’m handing over. For papers and reports: the Paper 1 draft in TACL and IEEE formats, the pilot report, the full semester report, the novelty memo, and the results dashboard. For data: MedScope version 0.3 with its builder, validator and splits, the three converted datasets, the annotation guide, the agreement study, the clinical review log, and the judge calibration. And for code: the full evaluation harness, every system, one-command run scripts, analysis scripts, and the frozen protocol. All of it is in the repository.

## 55. From pilot to publication

In spring, the first step is running the frozen protocol exactly once on the 134-case test split. That’s where the final numbers come from, and because nothing was tuned on it, they’ll be clean. Then I’ll add closed models, test chunked alignment to fix the long-document problem, expand clinical review if more reviewers are available, finalize and submit Paper 1, release the benchmark, code and outputs, and start Paper 2.

## 56. Paper 1 goes to TACL first

For publication, Paper 1 goes to TACL first. It’s the journal of the Association for Computational Linguistics, so the reviewers are NLP researchers who study exactly this kind of benchmark and sycophancy problem, and accepted papers get presented at a major ACL conference. If it’s not accepted, the backups are IEEE JBHI, where the IEEE version is already formatted, or an ACL conference through ACL Rolling Review. We submit to one venue at a time. Paper 2 will build on this benchmark and protocol.

## 57. Questions?

To wrap up: this semester I defined a new task, built a benchmark and a method, ran nine models, and showed that the strongest existing correction method collapses when corrections aren’t verified, while my pipeline holds for models of 27 billion and up. I met every target in my proposal and went beyond most of them. Thank you to Professor Metaxas, to Difei for guidance all semester, to Dr. Pradhan for her clinical review, and to my second annotator. I’m happy to take questions.
