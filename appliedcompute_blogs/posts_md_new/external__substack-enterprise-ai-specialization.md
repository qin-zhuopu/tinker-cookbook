---
title: "Yash Patil: Enterprise AI Specialization Is Now Economically Inevitable"
date: "2026-06-01"
source: "https://podcastalpha.substack.com/p/yash-patel-enterprise-ai-specialization"
type: "external-coverage"
publisher: "Podcast Alpha (Substack)"
context: "Transcript/summary of Yash Patil's talk at Stanford's MS&E 435 class hosted by Altimeter Capital's Apoorv Agrawal"
---

## Key takeaways

- Training a specialized AI model now costs 5% of what it did a year ago. DeepSeek's numbers prove it: V3 pre-training took 2.5M H800-hours. R1 RL training took 150K. That 20x cost drop removes the last excuse for not building in-house.
- General AI labs have run out of useful public data. The training data that actually drives enterprise performance is locked inside companies - proprietary workflows, schemas, and historical decisions - and frontier labs cannot touch it.
- In the RLVR era, whoever defines the benchmark controls the optimization target. Evals are no longer test infrastructure. They are a strategic asset most companies haven't built.
- Cursor already runs continual learning from user accept/revert signals. Their model gets better every day it runs. That is what a self-improving moat looks like.

---

## The 5% cost breakthrough

Training a specialized AI model for your enterprise now costs 5% of what it did a year ago. That is not an incremental improvement. That is a structural change in who can afford to build.

Yash Patil ran post-training at OpenAI for two years before founding Applied Compute. He was inside the operation when the cost curve broke. At Stanford's MS&E 435 class:

> "DeepSeek V3 pre-training took about 2.5 million H800 GPU-hours. The RL training that led to DeepSeek R1 was about 150K - around 5% of pre-training compute."

The method behind this is RLVR (reinforcement learning with verifiable rewards). It does not need labeled data. It needs a task where correct answers are checkable: code compiles or it doesn't, a menu matches a schema or it doesn't. The model attempts the task thousands of times, rewards flow from what works, and the model improves. No large GPU cluster. No human labeling operation. Just a defined quality standard and enough compute to run the trials.

As OpenAI scaled O1, O3, and Codex, more compute into RL kept producing better models. The 5% figure is today's floor.

## The data advantage is inside enterprises

Pre-training on public internet text is effectively done. Labs have scoured the web, bought old libraries, and scanned physical books. There is no meaningful public data left. The data that drives real enterprise performance lives inside companies: proprietary schemas, internal workflows, years of employee decisions with known outcomes.

DoorDash knows what a correct menu looks like. Goldman Sachs knows what a compliant trade looks like. No general model, however large, can learn this by training on Reddit and Wikipedia.

> "General models are smart geniuses that know nothing about your business. General models set the floor, but in order to set the ceiling, you need to build trained models, create these specialized systems."

Enterprises that close this gap build a compounding advantage. Each deployment generates more proprietary training data. General labs cannot replicate it, because the data is not for sale.

## Production cases

### DoorDash
DoorDash onboards more than 100,000 merchants a year. Each submits unstructured menu images. Converting those images into DoorDash's structured schema (with rules for modifiers, add-ons, and mix-and-match combinations) defeated every general model they tried. Applied Compute trained a VLM (vision-language model) using human corrections as ground truth, then ran RLVR to cut the error rate directly. The model now knows DoorDash's schema as well as DoorDash's engineers.

### Cognition/Windsurf
Applied Compute's model for Cognition and Windsurf flags bugs as a developer saves a file, in under two seconds. A large general model is too slow for that latency target. A small unspecialized model is not accurate enough. RLVR post-training hits both.

### Ramp
Ramp trained an RL model for fast spreadsheet search. General models couldn't match the cost and latency. The specialized one did.

Three domains. Same result: define the quality standard, run RLVR, outperform any general model on that specific task. For companies in finance, logistics, legal, or code, this is now a capital allocation question, not a research project.

## Evals as strategic assets

Evals are not testing infrastructure in the RLVR era. They are the optimization target.

When SWE-bench became the canonical software engineering benchmark, every major lab built its coding roadmap around climbing it. The lab that published SWE-bench did not just measure progress. It controlled the agenda.

> "Whatever hill you want to climb, you first define it with an eval. Then RL is an eval-maxing machine. You climb that hill, then it's on to the next eval."

JP Morgan's definition of a good compliance output is not public. Goldman's is not either. The company that formalizes that standard into a trainable eval owns the optimization target for years. Applied Compute's job is turning that institutional knowledge - corrections, edge cases, expert review - into evals that RLVR can actually climb.

Building internal evals today is a multi-year compounding decision. Most companies haven't started.

## Continual learning

RLVR needs a clean environment where outcomes are verifiable. The next step does not.

Continual learning means models improve directly from production signals, without labeled data or clean RL environments. The problem is that production feedback is delayed and noisy. A user accepting code is a weak signal. A downstream process succeeding three steps later is weaker still.

Cursor already does this. Their Composer model trains on user accept/revert behavior in production. Batches accumulate over hours, a gradient step fires, then repeat. Cursor's product gets better every day its users use it.

Applied Compute takes a different route: agents analyze past deployment logs, extract performance improvements, and apply them without retraining. Performance improves at constant cost.

The first company to close this loop at enterprise scale builds a model that compounds on its own production data.

## Investment implications

- **The 20x compute cost drop is priced nowhere.** RLVR post-training at 5% of pre-training cost means the build-vs.-buy calculus for enterprise AI has permanently shifted.
- **Evals are the enterprise's most underbuilt asset.** Every company has quality standards embedded in how it corrects AI outputs. Almost none have turned those corrections into a trainable eval.
- **Long Nvidia; cautious on data market.** 75% chip margins, demand far outpacing supply. The risk is lab in-sourcing - real but years away. On data: RLVR substitutes compute for human labels, which is structurally bad for data labeling businesses.
- **The data moat is more durable than the model moat.** Model capabilities are converging across labs. Proprietary training data does not converge - it accumulates.
