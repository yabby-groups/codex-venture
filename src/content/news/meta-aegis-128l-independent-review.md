---
category: "models"
summaryEn: "Meta’s AEGIS-128L study assigned hypothesis generation and falsification to different models, then had independent reviewers reproduce the key results. The reported advances apply to reduced-round variants."
summaryZh: "Meta 用不同模型提出和检验假设，再由独立复核者重做关键结果。报告中的新结果限于减少运算轮数的 AEGIS-128L。"
tags: ["meta", "ai-assisted-research", "cryptography", "reproducibility"]
titleEn: "Meta had independent reviewers rebuild the results of its AI-assisted cipher study"
titleZh: "Meta 的 AI 密码研究，让独立复核者从头重做关键结果"
editorial: {"score": 78, "tier": "standard", "audience": "core"}
published: "2026-12-05T00:00:20+08:00"
sources: [{"title": "Using AI to Expand the Cryptanalytic Frontiers of AEGIS-128L", "url": "https://engineering.fb.com/2026/12/02/security/using-ai-to-expand-the-cryptanalytic-frontiers-of-aegis-128l"}]
---
<p lang="zh-CN">在 Meta 对 AEGIS-128L 的研究中，一个模型提出假设，另一个模型负责尝试推翻它。关键结果还要由独立复核者从头重做。Rafael Misoczki 在 12 月 2 日的 Meta 工程博客中写道，只有经得住这套复核的主张才会写进报告。<a href="https://engineering.fb.com/2026/12/02/security/using-ai-to-expand-the-cryptanalytic-frontiers-of-aegis-128l">Meta 工程博客原文</a></p>

<p lang="en">In Meta’s study of AEGIS-128L, one model proposed hypotheses and another tried to disprove them. Independent reviewers then rebuilt the key results from scratch. Writing on Meta’s engineering blog on December 2, Rafael Misoczki said the report included only claims that held up through that process. <a href="https://engineering.fb.com/2026/12/02/security/using-ai-to-expand-the-cryptanalytic-frontiers-of-aegis-128l">Meta engineering post</a></p>

<p lang="zh-CN">报告中的新结果适用于刻意减少运算轮数的 AEGIS-128L。研究用这种弱化版本来衡量密码算法的安全余量。据 Misoczki 报告，完整轮数的版本经受住了此次研究。</p>

<p lang="en">The reported advances apply to versions of AEGIS-128L that were deliberately weakened by running fewer rounds. The study used those versions to assess the cipher’s security margin. Misoczki reported that the full-round cipher held up under this study.</p>

<p lang="zh-CN">把这套分工用到数据报告上，可以在复核开始前明确两项交付物。负责质疑的人要指出哪种观测会推翻结论，独立复核者则要从原始数据重新算出支撑结论的关键数字。发布前，团队可以据此检查反例是否出现，以及关键数字能否复现。</p>

<p lang="en">For a data report, the same division of work suggests two deliverables to agree on before review. Ask the skeptic to name an observation that would overturn the claim, and ask the independent reviewer to recompute the figure that supports it from the original data. Before publishing, the team can check whether the counterexample appeared and whether the figure was reproducible.</p>
