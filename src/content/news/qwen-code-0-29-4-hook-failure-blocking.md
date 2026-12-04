---
category: "coding"
summaryEn: "Command and HTTP hooks can now block the workflow if they fail at one of three events, including before a tool call."
summaryZh: "命令和 HTTP hook 现在可以在三个指定事件上因自身失败而阻断流程，其中包括工具调用前的检查。"
tags: ["qwen-code", "hooks", "automation"]
titleEn: "Qwen Code can now stop a tool call when its preflight check fails"
titleZh: "Qwen Code 现在可在前置检查失败时阻止工具调用"
editorial: {"score": 75, "tier": "standard", "audience": "core"}
published: "2026-12-04T10:00:05+08:00"
sources: [{"title": "Release v0.29.4", "url": "https://github.com/QwenLM/qwen-code/releases/tag/v0.29.4"}]
---
<p lang="zh-CN">如果 Qwen Code 在调用工具前要跑一项检查，现在可以让检查本身的失败阻止调用继续。12 月 4 日发布的 v0.29.4 为命令和 HTTP hook 增加了 <code>onFailure: block</code>。Hook 是在特定事件发生时运行的检查或其他操作。</p>

<p lang="en">If Qwen Code runs a check before calling a tool, a failure in the check itself can now stop the call from proceeding. Version 0.29.4, released December 4, adds <code>onFailure: block</code> for command and HTTP hooks. A hook runs a check or another action when a specific event occurs.</p>

<p lang="zh-CN">发布说明列出三个可用事件。<code>PreToolUse</code> 对应调用工具前，<code>UserPromptSubmit</code> 对应用户提交提示词时，<code>PermissionRequest</code> 对应请求权限时。盘点已有 hook 时，可以先找出流程必须依赖的检查。例如，工具调用前的策略服务如果必须给出结果，就可以给对应的 HTTP hook 启用阻断。通知类 hook 则可以按团队对通知失败的容忍度单独决定。</p>

<p lang="en">The release notes list three supported events. <code>PreToolUse</code> runs before a tool call, <code>UserPromptSubmit</code> on prompt submission, and <code>PermissionRequest</code> when permission is requested. When reviewing existing hooks, start with checks your workflow depends on. If a policy service must respond before a tool can run, its HTTP hook is a candidate for blocking. You can set the policy for notification hooks according to whether your team can tolerate a missed notification.</p>
