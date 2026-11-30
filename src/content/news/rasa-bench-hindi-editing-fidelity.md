---
category: "models"
summaryEn: "RASA-Bench checks fidelity before judging style. Its Hindi fiction and essay results suggest different details for editors to verify after an AI rewrite."
summaryZh: "RASA-Bench 先查改写是否忠于原稿，再评文风。印地语小说和随笔的结果提示，AI 润色后，两类稿件需要核对的细节不同。"
tags: ["hindi", "benchmarks", "editing"]
titleEn: "Nearly 3 in 10 Hindi audio fiction rewrites failed RASA-Bench’s fidelity check"
titleZh: "RASA-Bench 中，近三成印地语音频小说改写未通过忠实度检查"
editorial: {"score": 79, "tier": "standard", "audience": "core"}
published: "2026-11-30T11:03:48+08:00"
sources: [{"title": "Refine, Don't Reinvent: RASA-Bench for Source-Grounded Hindi Prose Refinement", "url": "https://arxiv.org/abs/2611.29750"}]
---
<p lang="zh-CN">在 RASA-Bench 的印地语改写测试中，音频小说有 29.5% 的改写未通过忠实度检查，短篇小说的比例为 9.1%。研究团队让八个模型润色 2,050 份 AI 初稿，共得到 16,400 份改写。只有忠实于原稿的版本才进入下一轮，由评审比较整体编辑质量。</p>

<p lang="en">In RASA-Bench’s Hindi editing tests, 29.5% of audio fiction rewrites failed the fidelity check, compared with 9.1% for short stories. The researchers had eight models revise 2,050 AI-generated drafts, producing 16,400 rewrites. Only rewrites that preserved the source draft advanced to the editorial preference comparison.</p>

<p lang="zh-CN">研究团队报告，叙事作品中导致改写出局的偏移涉及事件和人物身份，随笔里则涉及主张和证据。编辑可以照这个顺序核稿：先按文体逐项对照原稿，再挑读起来最自然的一版。论文摘要还报告，600 例人工复核中，忠实度判定的一致性为 0.925，而随笔的文风偏好较难达成一致。这些数字来自该基准的印地语样本。<a href="https://arxiv.org/abs/2611.29750">arXiv 预印本</a></p>

<p lang="en">The researchers report that disqualifying changes in fiction involved events and character identities, while in essays they involved claims and evidence. Editors can adopt the same order: check the details that matter for the genre against the source, then pick the version that reads best. The abstract also reports fidelity agreement of 0.925 in a 600-case human audit, with editorial preferences harder to agree on for essays. These figures apply to the benchmark’s Hindi samples. <a href="https://arxiv.org/abs/2611.29750">arXiv preprint</a></p>
