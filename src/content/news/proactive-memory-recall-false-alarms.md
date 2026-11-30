---
category: "agents"
summaryEn: "In LongMemEval replays, a recall threshold tuned to 5% false alarms with eight memories reached 84% to 100% with 2,048. Developers expanding a memory store can check for the same effect before rollout."
summaryZh: "LongMemEval 回放显示，主动召回门槛在 8 条记忆时的误报率为 5%，扩到 2048 条时升至 84%–100%。扩大记忆库前，可以用同一批对话测出旧门槛是否仍然合适。"
tags: ["agent-memory", "evaluation"]
titleEn: "A larger memory store made assistants much more likely to bring up the wrong thing"
titleZh: "记忆库一扩大，助手就更容易插错话"
editorial: {"score": 88, "tier": "featured", "audience": "core"}
published: "2026-11-30T14:15:49+08:00"
sources: [{"title": "The Price of Scale in Proactive Memory Recall", "url": "https://arxiv.org/abs/2610.34507"}]
---
<p lang="zh-CN">在 LongMemEval 的对话回放中，一个在 8 条记忆时误报率为 5% 的相似度门槛，原样用到 2048 条记忆时，误报率升到了 84%–100%。Yichuan Chen 和 Xin Wang 在 11 月 21 日修订的 arXiv 预印本 v4 中报告，这一现象出现在多种嵌入模型和线索类型上。即使当前轮没有值得主动提起的旧事，候选记忆越多，也越容易有一条碰巧超过门槛。</p>

<p lang="en">In LongMemEval conversation replays, a similarity threshold calibrated to a 5% false-alarm rate with eight memories produced false-alarm rates of 84% to 100% when applied unchanged to 2,048 memories. Yichuan Chen and Xin Wang reported the pattern across embedding models and cue types in the fourth version of their arXiv preprint, revised November 21. Even on turns that call for no proactive recall, a larger store gives more memories a chance to clear the threshold by accident.</p>

<p lang="zh-CN">作者还尝试把当前线索的得分与同一记忆库上的参考线索得分比较。以用户未经筛选的历史作为参考时，LongMemEval 上的误报率为 3%–6%，召回命中率与用标签调出的门槛相当。在 LoCoMo 上，换一批参考线索，误报率就可能偏高，也可能过于保守。扩容前可以固定一批无需主动回忆的对话轮次，用同一门槛分别回放小库和大库，比较误触发的轮次比例。若要重新校准，再用确有相关记忆的轮次检查命中率。</p>

<p lang="en">The authors also compared each current cue’s score with scores from reference cues against the same store. Using the user’s unfiltered history as the reference yielded 3% to 6% false alarms on LongMemEval, with a hit rate comparable to that of a threshold tuned with labels. On LoCoMo, different reference cues made the gate either too permissive or too conservative. Before expanding a memory store, replay the same turns that call for no recall against a small store and a large one at the same threshold, then compare how often each triggers. If you recalibrate, check the hit rate separately on turns with a relevant memory.</p>
