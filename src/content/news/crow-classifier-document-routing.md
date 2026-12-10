---
category: "coding"
summaryEn: "CROW 2.0 hands filing decisions to a classifier. The maintainer’s comparison suggests what to measure before changing the routing in your own knowledge base."
summaryZh: "CROW 2.0 把归档判断交给分类器。维护者的对照测试给出了两项可在自己知识库里复查的指标：token 用量和正确笔记的命中率。"
tags: ["crow", "document-retrieval", "llm-costs"]
titleEn: "CROW 2.0 uses fewer LLM tokens by changing who files the notes"
titleZh: "CROW 2.0 把笔记归档交给分类器，省下了多少 token？"
type: "workflows"
version: "CROW 2.0"
verified: "2026-12-10"
status: "current"
tested: false
editorial: {"score": 84, "tier": "standard", "audience": "core"}
published: "2026-12-10T08:00:37+08:00"
sources: [{"title": "Notes from building CROW 2.0, a memory for documents and agents", "url": "https://dev.to/marcosassarini/notes-from-building-crow-20-a-memory-for-documents-and-agents-2046"}]
---
<p lang="zh-CN">给文档选目录、判断它和旧笔记是否讲的是同一件事、决定该链接哪些笔记，这些操作在 CROW 的早期设计里都要调用大语言模型。维护者 Marco Sassarini 查日志时发现，这类判断占了多数调用。CROW 2.0 把这些有限选项交给一个返回概率的小型分类器，由程序按阈值决定是否交回大模型。写笔记和生成答案仍由大模型处理。</p>

<p lang="en">Choosing a folder, deciding whether a document covers the same topic as an existing note, and picking which notes to link all took LLM calls in the earlier CROW design. Maintainer Marco Sassarini found that those decisions accounted for most calls in his logs. CROW 2.0 gives those choices to a small classifier that returns probabilities. The code uses thresholds to decide when to hand a call back to the LLM, which still writes notes and answers.</p>

<p lang="zh-CN">Sassarini 用自己的 11 组语料做了对照，共 2,019 份文档、656 道问题。和由大模型负责路由的同库实现相比，新做法在他的测试中少用了 63% 的 LLM token，读到正确笔记的题目占比从 79% 升到 99.5%。这个比例衡量的是答案生成前是否读到了正确笔记。两项数字都来自维护者自测。<a href="https://dev.to/marcosassarini/notes-from-building-crow-20-a-memory-for-documents-and-agents-2046">Sassarini 的发布记录与测试说明</a></p>

<p lang="en">Sassarini compared the two routing implementations in the same library on 11 of his own corpora, totaling 2,019 documents and 656 questions. He reported 63% fewer LLM tokens with the classifier and an increase from 79% to 99.5% in the share of questions for which the system read the right note. That percentage measures what the system retrieved before writing an answer. Both figures come from the maintainer’s own runs. <a href="https://dev.to/marcosassarini/notes-from-building-crow-20-a-memory-for-documents-and-agents-2046">Sassarini’s release write-up and test notes</a></p>

<p lang="zh-CN">排查自己的知识库时，先从日志里分别统计选目录、判断是否合并、选链接和写作的调用次数与 token 用量。如果固定选项的判断消耗不少，挑一类先试分类器，低置信度的情况交回大模型。用同一批文档和问题做对照，同时看 token 用量和系统读到正确笔记的比例，再决定要不要扩大替换范围。</p>

<p lang="en">To audit your own knowledge base, use the logs to count calls and tokens for folder selection, merge decisions, link selection, and writing. If decisions with fixed options account for a substantial share of token use, try a classifier on one of them and send low-confidence cases back to the LLM. Run both paths on the same documents and questions. Check token use and how often the system reads the right note before extending the change.</p>
