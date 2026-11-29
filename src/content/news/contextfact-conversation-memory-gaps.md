---
category: "agents"
summaryEn: "The ContextFact preprint finds gaps that persist even with the full memory bank in view. A three-way replay can help developers pinpoint where to look for missing context."
summaryZh: "ContextFact 预印本发现，有些问题即使给模型看完整记忆库也答不出来。开发者可以用三组输入回放同一道题，定位上下文可能在哪一步丢失。"
tags: ["contextfact", "agent-memory", "retrieval"]
titleEn: "Why a conversation agent can still fail with its entire memory bank"
titleZh: "把整座记忆库交给 Agent，有些对话问题还是答不出来"
editorial: {"score": 81, "tier": "standard", "audience": "core"}
published: "2026-11-30T07:16:23+08:00"
sources: [{"title": "ContextFact: Remembering Facts in Context for Long-Term Conversational Agents", "url": "https://arxiv.org/abs/2611.29155"}]
---
<p lang="zh-CN">ContextFact 的作者发现，让模型读完整个长期对话记忆库，仍有些问题答不出来。作者还报告，在去重后的对话轮数相同的条件下，把相邻轮次放在一起更容易拿到所需证据，继续扩大窗口的收益则不稳定。ContextFact 据此为每条事实保留理解它所需的会话上下文，并把跨会话反复提到的对象关联到有原文支撑的事实。<a href="https://arxiv.org/abs/2611.29155">arXiv v1 预印本</a></p>

<p lang="en">The authors of ContextFact found that some questions remained unanswerable even when the model could read the entire long-term conversation memory bank. They also report that grouping adjacent turns made evidence easier to access at the same budget of unique turns, while widening the window further gave inconsistent gains. ContextFact uses that finding to keep the context needed to interpret each fact and link recurring entities across sessions to facts backed by the source dialogue. <a href="https://arxiv.org/abs/2611.29155">arXiv v1 preprint</a></p>

<p lang="zh-CN">排查一次答错的历史问答时，可以固定问题和模型，分别给它原始对话、完整记忆库和常规检索片段。原始对话能答而完整记忆库答错时，先检查写入记忆时是否丢了限定条件或指代对象。完整记忆库能答而检索片段答错时，先检查召回结果和片段边界。这样的回放适合缩小排查范围，单次结果只能提供线索。</p>

<p lang="en">To investigate a failed answer about a past conversation, hold the question and model fixed and replay it with the original dialogue, the full memory bank, and the normally retrieved excerpts. If the model answers correctly from the dialogue but fails with the full bank, check whether memory construction dropped a qualifier or a referent. If it succeeds with the full bank but fails with the excerpts, start with retrieval and chunk boundaries. A single replay gives you a lead to investigate.</p>
