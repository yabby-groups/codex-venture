---
category: "coding"
summaryEn: "Extension authors can cap model rounds for each subagent Turn with a setting Qwen Code validates at compile time."
summaryZh: "扩展作者可以用编译时校验的 maxTurns，为子 Agent 的每个 Turn 限制模型轮次。"
tags: ["qwen-code", "extensions", "subagents"]
titleEn: "Qwen Code 0.29.6 caps subagent model rounds per Turn"
titleZh: "Qwen Code 0.29.6 可限制子 Agent 每个 Turn 的模型轮次"
editorial: {"score": 56, "tier": "standard", "audience": "core"}
published: "2026-12-08T14:00:26+08:00"
sources: [{"title": "Release v0.29.6", "url": "https://github.com/QwenLM/qwen-code/releases/tag/v0.29.6"}]
---
<p lang="zh-CN">Qwen Code 12 月 7 日发布的 v0.29.6 允许扩展为子 Agent 声明 <code>maxTurns</code>。Qwen Code 在编译时校验这个值，运行时用它限制每个 Turn 内的模型轮次。评审扩展配置时，可以把它读成「子 Agent 在这一回合里最多能跑几轮模型」。<a href="https://github.com/QwenLM/qwen-code/releases/tag/v0.29.6">发布说明</a></p>

<p lang="en">Qwen Code v0.29.6, released December 7, lets extensions declare <code>maxTurns</code> for a subagent. Qwen Code validates the value at compile time and enforces it at runtime as a cap on model rounds within each Turn. When reviewing an extension, read the setting as the maximum number of model rounds the subagent gets in a single Turn. <a href="https://github.com/QwenLM/qwen-code/releases/tag/v0.29.6">Release notes</a></p>

<p lang="zh-CN">比如，若一个子 Agent 的任务通常只需要几轮模型调用，可以在扩展声明里给它设上限。包含多个 Turn 的会话会在各个 Turn 内分别受这个上限约束。要控制整场会话的 token 或费用，还得另外核算用量。</p>

<p lang="en">If a subagent’s job typically takes only a few model rounds, you can set that ceiling in the extension declaration. In a session spanning multiple Turns, the ceiling applies separately to each one. For a session-wide token or cost budget, track usage separately.</p>
