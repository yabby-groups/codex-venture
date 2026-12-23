---
category: "coding"
summaryEn: "Saved 5.5 model selections can move to 5.6, but effort and auto-compact preferences do not carry over. Enterprise plans and Bedrock Mantle have exceptions."
summaryZh: "保存的 5.5 模型选择可能迁移到 5.6，但 effort 和自动压缩设置不会继承；企业计划和 Bedrock Mantle 有例外。"
tags: ["claude-code", "models", "configuration"]
titleEn: "Claude Code's 5.6 migration leaves saved effort settings behind"
titleZh: "Claude Code 迁移到 5.6 时，需重新设置 effort 和自动压缩"
editorial: {"score": 75, "tier": "standard", "audience": "core"}
published: "2026-12-23T08:17:00+08:00"
sources: [{"title": "v2.1.354", "url": "https://github.com/anthropics/claude-code/releases/tag/v2.1.354"}]
---
<p lang="zh-CN">Claude Code 2.1.354 于 2026 年 12 月 21 日发布后，账户中保存的 Opus 5.5 和 Sonnet 5.5 选择可能迁移到对应的 5.6 模型；设置中写明的模型 ID 则保持不变。新模型不会继承为 5.5 保存的 effort（控制模型处理力度）或自动压缩窗口设置，effort 初始为 medium。</p>

<p lang="en">After Claude Code 2.1.354 was released on December 21, 2026, saved account selections for Opus 5.5 and Sonnet 5.5 may move to their 5.6 counterparts. Model IDs explicitly stored in settings remain unchanged. The new models do not inherit the effort level, which controls how much work the model applies, or the auto-compact window saved for 5.5; effort starts at medium.</p>

<p lang="zh-CN">如果会话行为发生变化，可用 <code>/effort</code> 和 <code>/autocompact</code> 重新设置；发布说明给出的切回 Opus 5.5 命令是 <code>/model claude-opus-5-5</code>。企业计划中的 5.6 模型默认关闭，管理员启用后相关选择才会迁移，且默认模型目前仍为 Opus 5.5。Amazon Bedrock 的 Mantle 端点暂不提供这两款 5.6 模型。</p>

<p lang="en">If session behavior changes, use <code>/effort</code> and <code>/autocompact</code> to set those preferences again. The release notes give <code>/model claude-opus-5-5</code> as the command to return to Opus 5.5. On Enterprise plans, the 5.6 models are initially disabled; relevant selections move only after an administrator enables them, and Opus 5.5 remains the default for now. Neither 5.6 model is yet available through Amazon Bedrock's Mantle endpoint.</p>
