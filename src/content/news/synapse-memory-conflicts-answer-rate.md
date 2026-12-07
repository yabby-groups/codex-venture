---
category: "coding"
summaryEn: "Synapse can abstain when project notes conflict. Read the developer’s keyword and semantic search results, then use the same two metrics to evaluate your own notes across clients."
summaryZh: "遇到冲突记录，Synapse 可以暂缓作答。用作者的关键词和语义检索测试读懂作答率与已作答正确率，再用两项指标评估团队自己的项目记忆。"
tags: ["synapse", "mcp", "ai-memory", "evaluation"]
titleEn: "When Synapse abstains on conflicting project notes"
titleZh: "项目记忆互相矛盾时，Synapse 何时会暂缓作答？"
type: "comparisons"
version: "Author-reported ABCD routing benchmark published 2026-12-06, source checked 2026-12-07"
verified: "2026-12-08"
status: "current"
tested: false
editorial: {"score": 81, "tier": "standard", "audience": "core"}
published: "2026-12-08T00:02:33+08:00"
sources: [{"title": "I built a memory for my AI that says \"not sure\" instead of making things up", "url": "https://dev.to/jose_heras_45914f114047c9/i-built-a-memory-for-my-ai-that-says-not-sure-instead-of-making-things-up-3hom"}]
---
<p lang="zh-CN">同一个项目如果留着两条指向不同部署方式的记录，Synapse 只有在最匹配的记录明显胜过所有给出不同答案的记录时才作答。开发者 Farith Heras Garcia 说，差距不够时，共享给多个 MCP 客户端的这套记忆服务会返回「不确定」或「未知」，给客户端留下向用户确认的机会。冲突记录会进入复核队列，用户也可以在记忆图上查看回答引用了哪些记录，并修改或删除旧条目。</p>

<p lang="en">If two project notes point to different deployment procedures, Synapse answers only when the best match clearly outranks every note that gives a different answer. Developer Farith Heras Garcia says the memory service, which can be shared across MCP clients, returns “uncertain” or “unknown” when it cannot pick a clear winner. That gives the client a chance to ask the user. Conflicting notes go into a review queue, and the memory map shows which notes an answer drew on and lets users edit or delete old entries.</p>

<p lang="zh-CN">Garcia 报告，他通过实际的 MCP 服务测试了 ABCD 数据集中 1,004 段留出的客服对话，每段要匹配 55 种流程之一。仅用关键词时，系统对 24% 的样本作答，其中 53% 答对。用 Ollama 和 EmbeddingGemma 在本地按语义检索时，系统对 57% 的样本作答，其中 86% 答对。两个百分比的分母不同。作答率看全部样本，已作答正确率只看系统给出答案的样本。数据来自作者 2026 年 12 月 6 日发布的客服路由测试，项目记忆的实际表现需要用自己的记录评估。<a href="https://dev.to/jose_heras_45914f114047c9/i-built-a-memory-for-my-ai-that-says-not-sure-instead-of-making-things-up-3hom">作者原文</a></p>

<p lang="en">Garcia reports testing 1,004 held-out customer support conversations from ABCD through the actual MCP server, routing each conversation to one of 55 procedures. Keyword search answered 24% of cases and got 53% of those answers right. Local semantic search with Ollama and EmbeddingGemma answered 57% and got 86% of those answers right. The two rates have different denominators. Answer rate covers every case, while accuracy covers only the cases where the system answered. These figures come from Garcia’s December 6, 2026 customer support benchmark. Performance on project memory needs to be measured with your own notes. <a href="https://dev.to/jose_heras_45914f114047c9/i-built-a-memory-for-my-ai-that-says-not-sure-instead-of-making-things-up-3hom">Original post</a></p>

<p lang="zh-CN">评估团队自己的场景时，可以把一组部署问题在两个客户端各问一遍，既放入答案明确的问题，也放入新旧记录可能互相冲突的问题。事先从团队认可的部署文档确定正确答案，再分别记下是否作答、已给答案是否正确，以及服务返回不确定时客户端有没有追问。这样能算出自己的两项比率，也能看出需要人工确认的情况在两个客户端里各是怎么处理的。</p>

<p lang="en">For a team trial, ask the same set of deployment questions in two clients. Include questions with clear answers and questions where old and new notes may conflict. Establish the expected answers from the team’s deployment docs first. Then log whether the service answered, whether each answer was right, and whether the client asked a follow-up when the service returned uncertainty. That gives you both rates for your own notes and shows how each client handles cases that need human confirmation.</p>
