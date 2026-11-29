---
category: "models"
summaryEn: "TradeoffBench found that even with fixed criterion scores, LLM judges could choose a winner the rubric did not support. That gives teams a concrete test for automated evaluation."
summaryZh: "TradeoffBench 固定分项分数后发现，LLM 裁判仍会选出评分表无法支持的赢家。团队可以用这类冲突样例验收自动评测。"
tags: ["llm-evaluation", "benchmarks", "rubrics"]
titleEn: "An LLM judge can pick a winner even when the rubric leaves it open"
titleZh: "评分表没定胜负，LLM 裁判还是选出了赢家"
editorial: {"score": 88, "tier": "featured", "audience": "core"}
published: "2026-11-29T20:15:57+08:00"
sources: [{"title": "When Rubrics Do Not Decide: Silent Value Completion in LLM Evaluation", "url": "https://arxiv.org/abs/2611.28940"}]
---
<p lang="zh-CN">一个回答更准确，另一个更完整。如果评分表没规定这两项冲突时怎么取舍，分项分数再精确，也可能推不出唯一赢家。11 月 24 日的 TradeoffBench 预印本把这一点单独拿出来测。作者直接给裁判固定的分项分数，省去给原文打分的环节。六个开放权重非推理裁判通过了所有一方占优和双方相等的对照，但在 1,345 个指标冲突案例中，各自有 9% 至 81% 的案例选出了规则无法支持的赢家。</p>

<p lang="en">One answer is more accurate and the other is more complete. If the rubric leaves that trade-off open, even exact scores on each criterion may leave the winner undetermined. In a November 24 preprint, the TradeoffBench authors isolated that problem by handing judges fixed criterion scores and removing the need to score the original responses. Six open-weight non-reasoning judges passed every dominance and equality control, yet picked winners the rules did not support in 9% to 81% of the 1,345 conflict cases, depending on the judge.</p>

<p lang="zh-CN">换回原始回答文本后，作者在 400 个经核实的冲突案例中观察到，GPT-6.1-sol 有 29.8% 的案例省略了支撑其裁决所需的取舍前提。做客服回复或代码答案的自动评测时，可以在验收集里加几组固定分数，让两份回答各赢一项。评分表没有规定优先级时，预期输出可以是「规则未决」。若业务需要强制选出赢家，就先写明优先级或权重，并约定哪些冲突交回人工。<a href="https://arxiv.org/abs/2611.28940">TradeoffBench 预印本</a></p>

<p lang="en">When the authors switched back to the original response text, GPT-6.1-sol omitted the trade-off assumption needed to support its verdict in 29.8% of 400 verified conflicts. For an automated evaluator of support replies or code answers, add fixed-score test cases in which each response wins on a different criterion. If the rubric leaves their priority open, the expected output can be “undetermined by the rubric.” If the workflow requires a winner, specify priorities or weights first and define which conflicts go to human review. <a href="https://arxiv.org/abs/2611.28940">TradeoffBench preprint</a></p>
