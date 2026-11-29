---
category: "models"
summaryEn: "HUB-J uses disagreements with human reviewers to find suspected biases, then tests them one at a time on examples where the model and humans originally agreed."
summaryZh: "HUB-J 从人机评分分歧里找可疑的偏差因素，再用原本意见一致的样例逐项测试，看哪处改动会让模型裁判翻票。"
tags: ["llm-as-a-judge", "evaluation", "bias"]
titleEn: "Humans kept their verdict. How to test why the model judge flipped"
titleZh: "人工判断没变，模型裁判翻票了？用单因素对照排查"
editorial: {"score": 74, "tier": "standard", "audience": "core"}
published: "2026-11-29T12:15:58+08:00"
sources: [{"title": "Auditing the Judge: Human-Derived Bias Discovery, Quantification, and Mitigation in LLM Judges", "url": "https://arxiv.org/abs/2611.33065"}]
---
<p lang="zh-CN">两条回复原本让人工和模型裁判选中了同一个答案。只改动其中一个可疑因素，再看人工判断保持不变时模型是否改判，就能把一次评分分歧变成可重复检查的问题。Hamin Koo、Chanjoo Jung、Fangzhao Wu 和 Jaehyung Kim 于 2026 年 11 月 24 日提交的 HUB-J 预印本，先从人机意见不一致的样例中找可疑因素，再用原本意见一致的样例做受控改动。</p>

<p lang="en">Human reviewers and a model judge initially prefer the same answer. Change one suspected factor and see whether the judge flips while the human verdict holds. That turns a scoring dispute into a test the team can repeat. In the HUB-J preprint, submitted on November 24, 2026, Hamin Koo, Chanjoo Jung, Fangzhao Wu, and Jaehyung Kim use human–model disagreements to identify candidate factors, then make controlled edits to cases where humans and models originally agreed.</p>

<p lang="zh-CN">作者用回归估计各因素对裁判决定的影响，并据此校正判断。论文报告，不同模型对这些因素的敏感度有差异，校正后由偏差驱动的改判减少。已有人工复核记录的团队可以先选一个可疑因素，制作一组只改这一处的对照样例，再记录人工判断不变时各裁判的改判比例。</p>

<p lang="en">The authors use regression to estimate each factor’s influence and adjust the judge’s decisions. They report that models differed in their sensitivity to the factors and that the correction reduced bias-driven flips. Teams with human review records can start with one suspected factor, edit only that feature in a set of examples, and track how often each judge flips on pairs where human reviewers keep the same verdict.</p>
