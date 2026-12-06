---
category: "coding"
summaryEn: "In a published Gemma 4 E2B benchmark, the 8 GB RTX 3050 read the same long document faster than the 4 GB GTX 1650 Ti, with similar recall. Compare full documents with relevant sections to find what limits your own lookup tasks."
summaryZh: "在一组 Gemma 4 E2B 测试中，8 GB RTX 3050 比 4 GB GTX 1650 Ti 读得快，找回的线索比例却相近。用几道已知答案的问题对照整篇和相关章节，就能判断自己的瓶颈是答不准还是等太久。"
tags: ["gemma-4-e2b", "llama-cpp", "local-inference", "long-context"]
titleEn: "Testing Gemma 4 E2B for document lookup before upgrading your GPU"
titleZh: "用 Gemma 4 E2B 查长文档，换显卡前先测整篇和章节"
type: "workflows"
version: "Gemma 4 E2B via llama.cpp, December 2026 benchmark"
verified: "2026-12-06"
status: "current"
tested: false
editorial: {"score": 79, "tier": "standard", "audience": "core"}
published: "2026-12-06T08:04:16+08:00"
sources: [{"title": "Long Contexts on Constrained Deployments: Gemma 4 E2B on a 4 GB GTX 1650 Ti", "url": "https://dev.to/gde/long-contexts-on-constrained-deployments-gemma-4-e2b-on-a-4-gb-gtx-1650-ti-34mj"}]
---
<p lang="zh-CN">在 xbill 12 月 4 日发表的测试中，4 GB GTX 1650 Ti 用 llama.cpp 跑 Gemma 4 E2B，读完一份约 127k token 的文档用了约 27 分钟，只找回约八分之一的隐藏码。换到 8 GB RTX 3050，同一测试读得更快，找回的比例仍约为八分之一。到了约 16k token（约 9,000 词）的档位，两张卡都找回了约三分之二的隐藏码，4 GB 卡首次读入文档用了 72 秒。<a href="https://dev.to/gde/long-contexts-on-constrained-deployments-gemma-4-e2b-on-a-4-gb-gtx-1650-ti-34mj">xbill 的原始测试</a></p>

<p lang="en">In xbill’s December 4 benchmark, Gemma 4 E2B took about 27 minutes to read a 127k-token document with llama.cpp on a 4 GB GTX 1650 Ti and recovered about one in eight hidden codes. An 8 GB RTX 3050 read the same input faster and also recovered about one in eight. At around 16k tokens, or roughly 9,000 words, both cards recovered about two-thirds of the codes. The 4 GB card took 72 seconds to read that input from scratch. <a href="https://dev.to/gde/long-contexts-on-constrained-deployments-gemma-4-e2b-on-a-4-gb-gtx-1650-ti-34mj">xbill’s original benchmark</a></p>

<p lang="zh-CN">xbill 在两张卡上使用了相同的文档、提示和随机种子。这些比例衡量的是作者设计的隐藏码检索任务。要判断自己的手册或报告该怎么喂，可以从约 16k token 的文档起测，选几道答案和出处都已知的问题。固定模型、提示和推理设置，每道题分别提供整篇文档和相关章节，记录答对几道、首次等到答案要多久。两轮都从新会话开始，统一从提交请求计时。</p>

<p lang="en">xbill used the same documents, prompts, and random seeds on both cards. The recovery rates come from the author’s hidden-code retrieval task. For your own manual or report, start with a document around 16k tokens and pick a few questions whose answers and locations you already know. Keep the model, prompt, and inference settings fixed. Ask each question with the full document and then with the relevant section. Start each run in a fresh session, time it from submission, and count how many answers are correct.</p>

<p lang="zh-CN">如果只给相关章节能答对更多题，就先按章节送入。如果整篇的正确率已经够用，主要问题是等待时间，再考虑换卡。实际使用时还要把找章节的时间算进去，尤其是你事先不知道答案在哪一节的时候。</p>

<p lang="en">If the section-only runs answer more questions correctly, start by supplying relevant sections. If full-document accuracy already meets your needs and the wait is what gets in your way, consider a faster GPU. When budgeting time for real use, include the time it takes to find the section, especially when you don’t already know where the answer lives.</p>
