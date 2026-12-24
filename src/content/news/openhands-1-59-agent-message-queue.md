---
category: "agents"
summaryEn: "OpenHands 1.59 adds browser message queuing during agent runs and fixes restored drafts whose Send button was disabled."
summaryZh: "OpenHands 1.59 支持代理运行期间排队浏览器消息，并修复恢复草稿后无法发送的问题。"
tags: ["openhands", "coding-agents", "browser", "release"]
titleEn: "OpenHands 1.59 adds a queue for follow-up agent instructions"
titleZh: "OpenHands 1.59 可在代理运行时排队后续指令"
editorial: {"score": 67, "tier": "standard", "audience": "core"}
published: "2026-12-24T10:00:26+08:00"
sources: [{"title": "v1.59.0", "url": "https://github.com/OpenHands/OpenHands/releases/tag/v1.59.0"}]
---
<h2><span lang="zh-CN">OpenHands 1.59 允许代理工作时排队下一条消息</span><span lang="en">OpenHands 1.59 lets you queue the next message while an agent is working</span></h2>

<p lang="zh-CN">OpenHands v1.59.0 在浏览器聊天中加入消息队列：代理处理当前任务时，用户可以先输入并排队下一条指令。这改变的是长任务的交互节奏，后续步骤可以提前写好，不必反复切回页面等待当前运行结束。</p>

<p lang="en">OpenHands v1.59.0 adds a browser chat queue, allowing users to enter and queue the next instruction while the agent is processing the current task. For long-running work, follow-up steps can be prepared in advance instead of waiting for each run to finish before typing again.</p>

<p lang="zh-CN">版本还修复了程序恢复 composer 草稿后 Send 按钮不可用的问题。对依赖草稿恢复或频繁连续下达任务的用户，这两个改动一起减少了输入丢失和等待造成的中断。发布说明同时列出 plain-HTTP 后端在 500 后出现 502 的 ingress 修复。</p>

<p lang="en">The release also fixes a case where Send stayed disabled after a composer draft was restored programmatically. Together, these changes reduce interruptions for users who restore drafts or issue several instructions in sequence. The notes also include an ingress fix for 502s after a 500 when using plain-HTTP backends.</p>
