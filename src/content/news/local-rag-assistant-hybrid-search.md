---
category: "open-source"
summaryEn: "On the project author’s 20 held-out questions, adding keyword search brought the top-four passage hit rate from 70% to 100%. A cited answer in the demo took 95 seconds on a laptop CPU."
summaryZh: "在作者的 20 道留出题中，加入关键词检索后，正确段落进入前四条的比例从 70% 升到 100%。另一次带引用的演示问答在笔记本 CPU 上耗时 95 秒。"
tags: ["local-rag", "hybrid-search", "bm25"]
titleEn: "D13 or D21? How Local RAG Assistant uses keyword search to find the right passage"
titleZh: "D13 还是 D21？本地文档助手用关键词检索找回正确段落"
type: "open-source"
version: "Repository README as of 2026-11-30"
verified: "2026-11-30"
status: "current"
tested: false
project: "b3f027606958eebca2007c349b59e10506f110c5124e28122ffb561d5edd8c59"
editorial: {"score": 79, "tier": "standard", "audience": "core"}
published: "2026-11-30T08:45:45+08:00"
sources: [{"title": "youssefmohammedex-code/local-rag-assistant", "url": "https://github.com/youssefmohammedex-code/local-rag-assistant"}]
---
<p lang="zh-CN">问本地文档助手「D13 号决策写了什么」，如果它找来的是 D21，先看正确段落排在第几。Youssef Mohammad Elsayed 的 Local RAG Assistant 用向量检索找语义相近的段落，再加入 BM25 关键词检索，提高标识符和标题的权重，最后合并两路排名。项目 README 报告，在基于私有文档的 20 道留出题上，正确段落进入前四条结果的比例从纯向量检索的 70% 升到了混合检索的 100%。</p>

<p lang="en">If you ask a local document assistant about decision D13 and it pulls up D21, start by checking where the right passage ranked. Youssef Mohammad Elsayed’s Local RAG Assistant uses vector search to find passages with similar meanings, adds BM25 keyword search with extra weight for identifiers and headings, then merges the two rankings. The project’s README reports that across 20 held-out questions on private documents, the right passage appeared in the top four results 70% of the time with vector search alone and 100% with hybrid search.</p>

<p lang="zh-CN">这 20 道题衡量的是段落能否被找回。评估回答本身，还得看生成的说法是否得到原文支持。作者展示过一次针对 httpcore PDF 文档的带引用问答，笔记本 CPU 实际用了 95 秒。给自己的知识库做检查时，可以选几组只差决策编号、版本号或函数名的问题，对照加入关键词检索前后，正确段落有没有进前四条。本文依据项目文档，未运行该项目。<a href="https://github.com/youssefmohammedex-code/local-rag-assistant">项目仓库</a></p>

<p lang="en">Those 20 questions measured whether the system could retrieve the right passage. To assess the answer itself, check whether the source text supports what the model says. In the author’s demo, one cited answer about the httpcore PDF documentation took 95 seconds on a laptop CPU. To try the retrieval check on your own knowledge base, write a few pairs of questions that differ only by decision ID, version number, or function name, then check whether the right passage makes the top four before and after adding keyword search. This article is based on the project documentation. We did not run the software. <a href="https://github.com/youssefmohammedex-code/local-rag-assistant">Project repository</a></p>
