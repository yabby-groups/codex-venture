---
category: "coding"
summaryEn: "A Lean Refactor Arena entry used local Qwen to search for shorter, cheaper-to-check proofs and reserved the final cleanup pass for deterministic code."
summaryZh: "一套 Lean Refactor Arena 参赛方案用本地 Qwen 搜索更短、检查成本更低的证明，再用确定性程序收尾。"
tags: ["lean", "codex", "qwen", "formal-verification"]
titleEn: "Codex and Qwen propose Lean proofs, and every required version gets a vote"
titleZh: "Codex 和 Qwen 改写 Lean 证明，候选须通过所有指定版本"
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2026-11-29T04:45:46+08:00"
sources: [{"title": "Verified Proof Refactoring with Codex and Qwen", "url": "https://arxiv.org/abs/2611.31762"}]
---
<p lang="zh-CN">在 Lean Refactor Arena 的 60 道题里，论文作者让本地运行的 Qwen 通过 Codex CLI 阅读源文件、查找声明并试写替代证明。宿主程序只在候选改善评分目标、保持定理陈述，并通过所有指定 Lean 版本的检查时才予以保留。评分目标同时考虑源码长度和证明检查成本。</p>

<p lang="en">On 60 Lean Refactor Arena problems, the preprint’s authors used a locally served Qwen model with the Codex CLI to read source files, look up declarations, and try replacement proofs. The host kept a candidate only if it improved the objective, preserved the theorem statement, and passed on every required Lean version. The objective accounts for both source length and proof-checking cost.</p>

<p lang="zh-CN">模型搜索后的本地平均综合分为 82.07，一轮确定性的 CPU 清理将分数提高到 82.18。作者报告，最终证明通过了全部 127 项证明与版本组合检查。这组竞赛结果给跨版本重构提供了一种可借鉴的分工：模型负责找候选，检查器负责验收，确定性程序负责收尾。<a href="https://arxiv.org/abs/2611.31762">论文预印本</a></p>

<p lang="en">Model search produced a local mean combined score of 82.07, and a deterministic CPU cleanup pass raised it to 82.18. The authors report that the final proofs passed all 127 required proof–version checks. The contest run illustrates a division of labor for cross-version refactoring. The model proposes candidates, the checker gates acceptance, and deterministic code handles cleanup. <a href="https://arxiv.org/abs/2611.31762">Preprint</a></p>
