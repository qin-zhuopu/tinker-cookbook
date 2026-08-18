---
title: "Scaling Data leads to SOTA Legal Performance on APEX-Agents"
date: "2026-06-25"
source: "https://www.mercor.com/blog/scaling-data-apex-agents/"
type: "external-coverage"
publisher: "Mercor Blog"
---

Applied Compute's model, trained on Mercor's agentic data, is now top of the APEX-Agents leaderboard in corporate law.

In January, we showed that fewer than 1,000 expert-labeled tasks could double an open-source model's performance on APEX-Agents, our frontier benchmark for cross-application, long-horizon tasks in professional services. The training trendline was near-linear, signaling that more data would keep yielding gains so we scaled the dataset for Applied Compute to almost 2,000 high-quality cases.

They post-trained GLM 4.7 and their new model **Applied Compute: Small** is now top of the APEX-Agents leaderboard in corporate law, with a Pass@1 score of 26.6% and a mean score of 54.8%. The new model places 4th on the APEX-Agents leaderboard overall by mean score, a dramatic improvement on GLM-4.7 which is 17th.

This is significant as GLM-4.7 is a strong open source model, but at 355B (MoE) and a total context length of 200k, it is much smaller than the commercial-grade models that it is now competing with.

## How has the model's behavior changed?

To understand what changed, we compared the trajectories of GLM-4.7 and Applied Compute: Small head-to-head.

On average, Applied Compute: Small consumes roughly 2 million tokens per trajectory, 4x the token usage of GLM-4.7, and much closer to frontier models like Gemini 3.1 Pro and Claude Opus 4.6. But GLM-4.7 can be served for as little as $0.50 per million input tokens, while Opus 4.6 costs 20× that for long tasks and GPT 5.2 Pro costs 40×. This represents a substantial difference in the economic utility of each dollar spent on tokens.

**Key behavioral changes:**

- **Applied Compute: Small completes tasks in far fewer steps (43 vs. 72)** than its base model. Its step distribution is tightly concentrated, while GLM-4.7 exhibits a long tail extending past 150 steps. This is driven in part by doom-looping behavior, where GLM-4.7 repeatedly attempts broken tool calls or falls into cycles.

- **Applied Compute: Small learnt to rely on code execution**, using it at least once in 98% of trajectories. It also searches the file system 96% of the time, and typically either reads at least one PDF (84% of the time) or xlsx file (63% of the time). In contrast, GLM-4.7 only uses code execution in 19% of trajectories and often fails to read in the right documents.

- **Richer final outputs**: The average number of tokens in Applied Compute: Small's final outputs is ~3x that of GLM-4.7 (1,956 vs 631). This indicates the model is not just scattergunning information but producing more substantive answers.

## Has the model lost any capabilities?

We evaluated GLM-4.7 and Applied Compute: Small on two industry standard benchmarks, HLE and GPQA, to measure whether Applied Compute: Small has regressed, potentially losing other valuable capabilities while improving at APEX-Agents.

We see a small improvement on GPQA of 0.4pp and a small decrease on HLE of 1.3pp. Neither of these differences are statistically significant and we did not find evidence of Applied Compute: Small losing general capabilities.

## Conclusion

In January, we showed that fewer than 1,000 expert-labeled tasks could nearly double an open-source model's performance on APEX-Agents. By scaling to 2,000 cases, Applied Compute: Small now leads the corporate law leaderboard outright, outperforming models that are orders of magnitude more expensive to serve.

This result reinforces a broader thesis at Mercor — quality expert data, paired with the right post-training infrastructure, can close gaps on model performance. The behavioral changes we observe (more effective tool use, fewer wasted steps, richer final outputs) suggest that the model is not just memorizing patterns but learning the requirements of professional work.

For Mercor, post-training is a vital part of our stack. It validates the quality of our data, helps us allocate experts to produce measurable and generalizable performance gains, and drives our failure analyses, letting us understand not just how often models fail, but why, and how to fix it.
