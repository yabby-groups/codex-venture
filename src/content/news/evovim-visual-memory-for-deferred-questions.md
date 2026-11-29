---
category: "agents"
summaryEn: "EvoViM retains images and revises how it uses them after failures. Its evaluation suggests a test for browser agents: ask about what was on screen only after browsing ends."
summaryZh: "EvoViM 保留图像，并根据失败案例修改使用图像的方式。论文的评估给浏览器代理提供了一个测试思路：先结束浏览，再问画面细节。"
tags: ["evovim", "visual-memory", "multimodal-agents"]
titleEn: "What should a visual agent keep before it knows the question?"
titleZh: "问题还没问，视觉代理该留下哪些画面？"
editorial: {"score": 85, "tier": "featured", "audience": "core"}
published: "2026-11-29T21:46:10+08:00"
sources: [{"title": "EvoViM: Recursively Self-Evolving Visual Agents for Exploration with Deferred Queries", "url": "https://arxiv.org/abs/2611.28574"}]
---
<p lang="zh-CN">如果用户浏览结束后才问「蓝色按钮在哪」，能不能回答，取决于代理当时保留了什么。Xinyu Cao、Tianjie Ju 和 Zhuosheng Zhang 在 11 月 24 日修订的 EvoViM 预印本中，让一个参数冻结的多模态模型根据交互经验改写用于记忆和任务操作的程序。程序会保留图像并直接处理像素。任务失败后，模型会追查哪些操作丢掉或用错了视觉证据，再修改程序。</p>

<p lang="en">If a user asks “Where was the blue button?” after browsing has ended, the answer depends on what the agent kept. In the EvoViM preprint revised on November 24, Xinyu Cao, Tianjie Ju, and Zhuosheng Zhang use a frozen multimodal model to revise a program that handles both memory and task operations. The program retains images and works directly with pixels. After a failure, the model traces which operations lost or misused visual evidence and revises the program.</p>

<p lang="zh-CN">作者用三种多模态模型评估了六项任务，其中三项在探索结束后才提问。在留出的测试回合上，EvoViM 的六项任务平均分比主对比中得分最高的基线 AutoMem 高出 31.3 至 47.6 分，幅度随模型而异。做浏览器代理时，可以把同一组位置和外观问题留到浏览结束，再分别用仅保留摘要和同时保留截图的两套记录作答，找出摘要漏掉了哪些细节。<a href="https://arxiv.org/abs/2611.28574">EvoViM 预印本</a></p>

<p lang="en">The authors evaluated three multimodal models on six tasks, including three where the questions arrived after exploration. On held-out episodes, EvoViM’s average score across all six tasks was 31.3 to 47.6 points higher than AutoMem, the strongest baseline in the main comparison, depending on the model. To test a browser agent, save the same questions about location and appearance until browsing is over, then answer them from a summary alone and from a summary with screenshots to see which details the summary dropped. <a href="https://arxiv.org/abs/2611.28574">EvoViM preprint</a></p>
