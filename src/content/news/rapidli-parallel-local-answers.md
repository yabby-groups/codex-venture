---
category: "open-source"
summaryEn: "Rapidli can write several parts of a local model’s answer at once on an NVIDIA GPU. The trade-off is that each part is drafted without seeing what the others have written."
summaryZh: "Rapidli 能在 NVIDIA 显卡上并行起草同一条本地模型回复的多个部分。各部分独立生成，适合能分开写的内容。"
tags: ["rapidli", "local-inference", "nvidia"]
titleEn: "Rapidli drafts one answer in parallel, but its sections can repeat each other"
titleZh: "Rapidli 并行写一条长回答，相邻段落可能重复"
editorial: {"score": 76, "tier": "standard", "audience": "core"}
published: "2026-11-30T04:45:34+08:00"
sources: [{"title": "JozefJarosciak/Rapidli", "url": "https://github.com/JozefJarosciak/Rapidli"}]
---
<p lang="zh-CN">Rapidli 会先给本地模型的长回答列提纲，再让多条生成通道同时写各部分。通道之间读不到彼此写出的文本。提纲可以约定顺序，但按项目文档的说明，相邻部分仍可能重复同一个观点，甚至写出相似的开头。<a href="https://github.com/JozefJarosciak/Rapidli">项目仓库</a></p>

<p lang="en">Rapidli outlines a long answer from a local model, then writes its parts in parallel across multiple generation lanes. Each lane works without access to the text the others are writing. The outline can set the order, but the project documentation says adjacent sections can still repeat the same idea or start the same way. <a href="https://github.com/JozefJarosciak/Rapidli">Project repository</a></p>

<p lang="zh-CN">各自说明一项功能的条目适合先试并行。后半段必须引用前半段推导结果的回答，可以从回答菜单选择单路重写。项目目前只支持 NVIDIA 显卡，README 展示的速度来自作者在 RTX 4090 上的演示。本文依据项目文档，未运行测试。</p>

<p lang="en">Parallel generation is worth trying for entries that each explain a separate feature. If the second half of an answer needs to use a result derived in the first, the answer menu offers a single-lane rewrite. Rapidli currently supports NVIDIA GPUs only, and the README’s speed figures come from the project’s RTX 4090 demo. This coverage is based on the documentation, with no hands-on testing.</p>
