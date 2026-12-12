---
category: "agents"
summaryEn: "The benchmark’s 2,413 scenarios put tool use in the context of changing personal information. The study suggests a concrete addition to assistant tests: check the event ID and date alongside the tool name."
summaryZh: "ASTRA-bench 用 2,413 个场景测试助理能否根据变化的个人信息调用工具。做日历助理时，可以把会议 ID 和日期也写进测试断言。"
tags: ["astra-bench", "tool-use", "agent-evaluation"]
titleEn: "ASTRA-bench finds tool arguments are a bottleneck for personal assistants"
titleZh: "ASTRA-bench 发现，个人助理的一道难关是填对工具参数"
editorial: {"score": 87, "tier": "featured", "audience": "core"}
published: "2026-12-12T18:00:37+08:00"
sources: [{"title": "ASTRA-bench: Evaluating Tool-Use Agent Reasoning and Action Planning with Personal User Context", "url": "https://machinelearning.apple.com/research/astra-bench"}]
---
<p lang="zh-CN">日历助理选对了改期工具，仍可能传错会议 ID。Zidi Xiu 等人在苹果研究网站发表的 ASTRA-bench 研究中报告，包括 Claude 4.5 Opus 和 DeepSeek-V3.2 在内的受测模型，在复杂场景下表现下降，生成工具参数是评测中的主要瓶颈。<a href="https://machinelearning.apple.com/research/astra-bench">苹果研究论文页</a></p>

<p lang="en">A calendar assistant can call the right rescheduling tool and still pass the wrong event ID. In the ASTRA-bench study published on Apple’s research site, Zidi Xiu and colleagues report that the evaluated models, which included Claude 4.5 Opus and DeepSeek-V3.2, performed worse in high-complexity scenarios. Generating tool arguments was the main bottleneck in the evaluation. <a href="https://machinelearning.apple.com/research/astra-bench">Apple research publication</a></p>

<p lang="zh-CN">基准围绕四个角色的生活事件生成了 2,413 个场景，让助理在随时间变化的个人上下文中使用可交互的工具。论文页提供执行环境和评估脚本的入口。</p>

<p lang="en">The benchmark builds 2,413 scenarios around life events for four personas. Assistants use interactive tools while working with personal context that changes over time. The publication links to the execution environment and evaluation scripts.</p>

<p lang="zh-CN">已有工具调用测试的开发者，可以在检查工具名之后逐字段核对参数。比如，在测试日历助理时放入两场同名会议，让请求指向其中一场，再断言会议 ID 和目标日期都对应用户指定的那次改期。</p>

<p lang="en">If you already test tool calls, add field-by-field assertions alongside the tool name check. For a calendar assistant, try a fixture with two meetings that share a title. Ask to move one of them, then assert that the call carries both the intended event ID and the requested new date.</p>
