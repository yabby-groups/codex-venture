---
category: "open-source"
summaryEn: "The v0.1.3 research preview separates a compact model request from a full local journal, so developers can recover details a summary leaves out."
summaryZh: "Stratavell v0.1.3 研究预览把发给模型的精简上下文与完整的本地日志分开。摘要省掉的细节仍可按 ID 找回。"
tags: ["stratavell", "context-management", "agent-development"]
titleEn: "Stratavell compacts agent context and keeps raw tool output retrievable"
titleZh: "Stratavell 压缩 Agent 上下文后，仍能按 ID 找回工具输出"
type: "open-source"
version: "v0.1.3 research preview"
verified: "2026-11-30"
status: "current"
tested: false
project: "2730c45d5d96e42cc07a8c0b33b35ac1a44a27899bbd2d68613eac63891536db"
editorial: {"score": 79, "tier": "standard", "audience": "core"}
published: "2026-11-30T12:35:17+08:00"
sources: [{"title": "TobiasLogic/stratavell", "url": "https://github.com/TobiasLogic/stratavell"}]
---
<p lang="zh-CN">一次工具调用的完整报错可以从模型请求里压缩掉，原文仍可按 ID 找回。Stratavell v0.1.3 的 README 把两件事分开处理。本地日志完整保留消息、工具调用和输出。发给模型的请求视图保留近期原文和固定的用户指令，较早的记录则可用摘要呈现，或隐藏部分工具观察结果。</p>

<p lang="en">A full error message can be compacted out of a model request and still be retrieved by ID. The Stratavell v0.1.3 README describes how the engine handles those jobs separately. A local journal retains messages, tool calls, and outputs in full. The model request keeps recent work verbatim and pins standing user instructions, while older records may be summarized or have some tool observations masked.</p>

<p lang="zh-CN">做长任务 Agent 时，可以用这套设计区分每轮推理必须看到的内容，以及只在排错时需要精确取回的记录。项目以 Go 实现，采用 Apache 2.0 许可证。维护者将 v0.1.3 标为研究预览，公布的结果来自生成的固定轨迹、重建的基线和模拟的提示缓存。真实自主编码任务仍待评估。本文依据项目文档，未运行项目。<a href="https://github.com/TobiasLogic/stratavell">查看 Stratavell 仓库</a></p>

<p lang="en">For a long-running agent, this design gives developers a way to decide what the model needs on every turn and what only needs to be retrievable verbatim during debugging. Stratavell is written in Go and licensed under Apache 2.0. The maintainer labels v0.1.3 a research preview and reports results from generated fixed trajectories, reconstructed baselines, and a simulated prompt cache. Real autonomous coding tasks remain unevaluated. This article draws on project documentation. We did not run the software. <a href="https://github.com/TobiasLogic/stratavell">View the Stratavell repository</a></p>
