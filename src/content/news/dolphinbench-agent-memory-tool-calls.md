---
category: "agents"
summaryEn: "DolphinBench puts memory to work in 600 simulated workplace tasks. A preprint reports 503 completions for a Memanto setup and offers a test pattern developers can adapt."
summaryZh: "DolphinBench 用 600 项模拟办公任务检验 Agent 能否在执行时用上旧信息。预印本报告一套 Memanto 配置完成了其中 503 项，这类测试也可用于检查自家工具调用。"
tags: ["agent-memory", "tool-use", "benchmarks"]
titleEn: "A memory test for agents that have to act on what they remember"
titleZh: "测 Agent 记忆，看它能不能把更新发到记住的频道"
editorial: {"score": 83, "tier": "standard", "audience": "core"}
published: "2026-11-29T17:15:53+08:00"
sources: [{"title": "Evaluating Memanto on DolphinBench for AI Agents", "url": "https://arxiv.org/abs/2611.28231"}]
---
<p lang="zh-CN">用户只说「把更新发到团队频道」，Agent 得从先前的交流中找出频道，再把它填进工具调用。11 月 24 日的 Memanto 预印本摘要报告，DolphinBench 用 600 项经验证依赖记忆的模拟办公任务考查这类能力。Memanto 搭配 Hermes 和 GPT-6-Luna，在每次对话最多迭代 6 次的设置下完成了 503 项。</p>

<p lang="en">When a user says “post the update in the team channel,” the agent has to recover the channel from an earlier interaction and pass it to the tool. The November 24 Memanto preprint abstract describes how DolphinBench tests this kind of behavior across 600 simulated workplace tasks verified to require memory. Memanto, running in Hermes with GPT-6-Luna and up to six iterations per conversation, completed 503 tasks.</p>

<p lang="zh-CN">论文引用的 Mem0 配置使用 GPT-5.6-Luna，迭代上限为 60 次，完成了 424 项。两组的基础模型和迭代预算都不同，数字比较的是整套系统。给自己的办公 Agent 测记忆时，可以在前一次会话交代频道或收件人，下一次只提出任务，再检查实际工具参数和执行结果。</p>

<p lang="en">The Mem0 configuration cited in the preprint completed 424 tasks using GPT-5.6-Luna and a cap of 60 iterations. Both the base model and the iteration budget differed, so the figures compare whole systems. To test memory in a workplace agent, specify a channel or recipient in one session, give only the task in the next, and check the actual tool arguments and outcome.</p>
