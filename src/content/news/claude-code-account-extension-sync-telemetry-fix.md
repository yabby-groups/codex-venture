---
category: "coding"
summaryEn: "Claude Code v2.1.341 fixes an account sync bug tied to two environment variables and VS Code’s telemetry setting. If your skills or plugins are missing, check the version before changing those settings."
summaryZh: "Claude Code v2.1.341 修复了与两个环境变量及 VS Code 遥测开关有关的账户同步故障。遇到扩展缺失，可以先核对版本，保留原有遥测设置。"
tags: ["claude-code", "vs-code", "telemetry", "skills", "plugins"]
titleEn: "Claude Code fixes missing account skills and plugins when telemetry is off"
titleZh: "关了遥测后账户扩展不见了？Claude Code v2.1.341 修复了同步故障"
editorial: {"score": 67, "tier": "standard", "audience": "core"}
published: "2026-12-10T10:00:13+08:00"
sources: [{"title": "v2.1.341", "url": "https://github.com/anthropics/claude-code/releases/tag/v2.1.341"}]
---
<p lang="zh-CN">如果关掉遥测后，Claude Code 里看不到原本在 claude.ai 账户中的 Skills 或 Plugins，先查 Claude Code 的版本。Anthropic 在 12 月 9 日发布的 v2.1.341 中修复了三种会导致账户扩展同步失败的情况：设置了 DISABLE_TELEMETRY、设置了 DO_NOT_TRACK，或在 VS Code 中关闭了编辑器遥测。</p>

<p lang="en">If your claude.ai account skills or plugins disappeared from Claude Code after you turned off telemetry, check your Claude Code version. Anthropic’s December 9 release, v2.1.341, fixed three conditions that could prevent account extensions from syncing. The bug could occur when DISABLE_TELEMETRY or DO_NOT_TRACK was set, or when editor telemetry was turned off in VS Code.</p>

<p lang="zh-CN">先确认缺失的扩展来自 claude.ai 账户，再核对当前版本和上述设置。如果版本早于 v2.1.341，且符合其中一种情况，可以升级后保留原有遥测设置，检查扩展是否重新出现。</p>

<p lang="en">First confirm that the missing extensions come from your claude.ai account, then check your version and telemetry settings. If you’re on a version earlier than v2.1.341 and one of those conditions applies, upgrade and check whether the extensions reappear with your existing telemetry settings.</p>
