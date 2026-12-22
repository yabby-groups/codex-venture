---
category: "coding"
summaryEn: "A documented Wordometer round shows how a zero score can eliminate candidates—and why the agent’s prior access to the practice tags matters."
summaryZh: "Wordometer 的一局记录展示了零分如何排除候选词，也说明了 Agent 事先见过练习标签这一条件为什么重要。"
tags: ["browser-agents", "word-games", "reasoning"]
titleEn: "A Zero-Score Guess Helped Narrow a Word Game to One Answer"
titleZh: "猜词得零分，反而帮忙把答案缩到一个"
type: "comparisons"
version: "Wordometer practice mode; documented round published 2026-12-21"
verified: "2026-12-22"
status: "current"
tested: false
editorial: {"score": 68, "tier": "standard", "audience": "core"}
published: "2026-12-22T20:06:19+08:00"
sources: [{"title": "Can an AI Agent Beat You at a Semantic Word Game?", "url": "https://dev.to/playfulprogramming/can-an-ai-agent-beat-you-at-a-semantic-word-game-2mee"}]
---
<p lang="zh-CN">猜到零分也能推进解题。Luca Del Puppo 记录了浏览器 Agent 在 Wordometer 编程词汇练习模式中的一局：它先猜 javascript，得到 0.200；再猜 react，得到 0.000；第三次猜 node，得到 0.200。第四次它猜 debugger，得分 1.000，游戏显示猜中。</p>

<p lang="en">A score of zero can still move a word game forward. Luca Del Puppo documented a browser agent playing a programming-word practice round of Wordometer: it guessed javascript for 0.200, react for 0.000, and node for 0.200. Its fourth guess, debugger, scored 1.000 and won the round.</p>

<p lang="zh-CN">练习模式里，每个词有五个标签，每共享一个标签得 0.2 分。Del Puppo 在游戏结束后用完整标签表复盘：javascript 的反馈留下七个可能词；结合 react 的零分，可以排除与 react 共享标签的候选词；再结合 node 的反馈，只剩 debugger。零分有用，是因为它说明答案与这次猜测没有共享标签。</p>

<p lang="en">In practice mode, each word has five tags, and each shared tag is worth 0.2 points. Reviewing the round afterward with the complete tag list, Del Puppo found that javascript left seven possible words. React’s zero ruled out candidates sharing its tags; combined with node’s feedback, only debugger remained. The zero helped because it showed that the answer shared no tags with that guess.</p>

<p lang="zh-CN">这是一局有上下文的演示，而不是公平的人机能力比较：作者说，Agent 操作 Chrome 中的按钮并读取反馈，但此前也在制作演示时见过源码和练习标签。候选集是作者事后重建的，不能据此断定 Agent 当时采用了同样的推理。</p>

<p lang="en">This was a demonstration with extra context, not a fair human-versus-agent comparison. Del Puppo says the agent operated buttons in Chrome and read the feedback, but had also seen the source code and practice tags while working on the demo. The candidate sets are his reconstruction after the game; they do not establish that the agent reasoned the same way during play.</p>
