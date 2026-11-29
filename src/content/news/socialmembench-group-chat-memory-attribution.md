---
category: "agents"
summaryEn: "SocialMemBench tests whether group-chat memory preserves details such as who objected. Four evaluated frameworks scored below retrieval over uncompressed messages on the authors’ synthetic groups."
summaryZh: "SocialMemBench 把「谁反对过」这类归因问题纳入群聊记忆评测。四个受测框架在作者构建的合成群组上均低于原文检索基线。"
tags: ["agent-memory", "group-chat", "benchmarks"]
titleEn: "Can a group-chat bot remember who objected?"
titleZh: "群聊 Bot 记住了最后的决定，还记得谁反对吗？"
editorial: {"score": 87, "tier": "featured", "audience": "core"}
published: "2026-11-29T16:15:53+08:00"
sources: [{"title": "SocialMemBench: Are AI Memory Systems Ready for Social Group Settings?", "url": "https://arxiv.org/abs/2605.17789"}]
---
<p lang="zh-CN">群聊机器人可能答对「聚餐定在周五」，却把反对周五的人认错。SocialMemBench 把这类归因问题放进记忆评测。论文 v2 的摘要报告，在 43 个群组网络上，Mem0、LangMem、Graphiti 和 Cognee 的得分介于 0.12 和 0.18，保留原文的检索基线得分为 0.346。评测使用人工核验的合成群组，覆盖五类社交群组，每组 4 至 30 人。<a href="https://arxiv.org/abs/2605.17789">论文记录</a></p>

<p lang="en">A group-chat bot might correctly recall that dinner was set for Friday and still name the wrong person as having objected. SocialMemBench puts that kind of attribution question into a memory benchmark. The v2 abstract reports scores of 0.12 to 0.18 for Mem0, LangMem, Graphiti, and Cognee across 43 group networks, versus 0.346 for retrieval over uncompressed messages. The benchmark uses human-verified synthetic groups across five social archetypes, with 4 to 30 members per group. <a href="https://arxiv.org/abs/2605.17789">Paper record</a></p>

<p lang="zh-CN">给自己的 Bot 写回归用例时，可以让群里定在周五，让小林明确反对，再让另一位成员说明自己只能晚到。分别问最终决定、谁反对、谁有例外，并用同一段对话的原文检索结果作对照。论文给出的是合成群组上的分数，这个小测试可以检查你的 Bot 在压缩消息后是否仍保留这些区别。</p>

<p lang="en">For a regression test in your own bot, have the group settle on Friday, one member explicitly object, and another say they can only arrive late. Ask separately what the group decided, who objected, and whose plans were an exception. Compare the answers with retrieval over the same raw messages. The paper reports scores on synthetic groups, and this small test checks whether your bot preserves those distinctions after compressing messages.</p>
