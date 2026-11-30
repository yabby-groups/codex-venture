---
category: "models"
summaryEn: "In Railbound-Bench, visual feedback often helped models clear a reported fault, but it offered no advantage over fresh retries at the same 40,000-token budget."
summaryZh: "Railbound-Bench 的视觉反馈能帮助模型排除部分已知故障，但在同为 4 万 token 的预算下，修订表现没有超过从头重试。"
tags: ["railbound-bench", "agent"]
titleEn: "In Railbound-Bench, 175 revisions cleared the reported fault and 43 solved the puzzle"
titleZh: "Railbound-Bench 中，175 次修订排除了已知故障，其中 43 次解出整道题"
editorial: {"score": 85, "tier": "featured", "audience": "core"}
published: "2026-11-30T14:45:43+08:00"
sources: [{"title": "Seeing Is Not Planning: Spatiotemporal Planning and Plan Repair in Multimodal LLMs", "url": "https://arxiv.org/abs/2611.28726"}]
---
<p lang="zh-CN">GPT-6.1 Terra 在 Railbound-Bench 的受控实验中完整抄对了 97.2% 的棋盘。给它正确的文字版轨道布局，它有 91.3% 的时候能预测对全部四个指定的未来状态。轮到它自己铺轨，首份方案的解题率降到 22.8%。</p>

<p lang="en">In a controlled Railbound-Bench experiment, GPT-6.1 Terra transcribed 97.2% of boards exactly. Given a correct track layout in text, it predicted all four requested future states correctly 91.3% of the time. When it had to lay the tracks itself, 22.8% of its first layouts solved the puzzle.</p>

<p lang="zh-CN">Siyuan Li、Ethan Lin、Xiang Li 和 Tianming Liu 在 11 月 21 日提交的预印本中，让模型在轨道数量受限的条件下交出完整布局，再由模拟器同时驱动所有车厢。失败后，模型可以根据运行画面改交方案，最多尝试五次。作者记录的 417 次首轮修订中，175 次消除了反馈指出的故障，其中只有 43 次解开了整道题。在同为 4 万 token 的预算下，借助视觉反馈修订的表现没有超过从头重试。</p>

<p lang="en">In their November 21 preprint, Siyuan Li, Ethan Lin, Xiang Li, and Tianming Liu gave models a track budget and asked them to submit a complete layout. A simulator then moved all the cars at once. After a failure, models could use visual feedback to submit a revised layout, with up to five attempts in total. Of 417 first revisions, 175 cleared the reported fault. Only 43 of those solved the puzzle. At the same 40,000-token budget, revising with visual feedback performed no better than starting over.</p>

<p lang="zh-CN">给截图驱动的 Agent 调重试策略时，可以用同一批失败任务、同样的 token 预算，对照「看报错再改」和「从头再跑」。分别记录原故障是否消失、整项任务是否完成。这样才能看出反馈多解决的是哪一类问题。</p>

<p lang="en">For a screenshot-driven agent, compare feedback-guided revision with a fresh retry on the same failed tasks and at the same token budget. Track whether the original fault goes away and whether the full task succeeds. The two measures show where the feedback is helping.</p>
