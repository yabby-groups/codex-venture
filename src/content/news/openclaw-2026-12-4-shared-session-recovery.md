---
category: "agents"
summaryEn: "The December 7 release changes task recovery for shared assistants. During an upgrade, check whether OpenClaw saved the requester’s identity and whether someone else joined the session."
summaryZh: "团队群聊助手升级时，可以核对两项恢复条件：系统是否保存了原请求人，以及会话是否已有其他成员加入。"
tags: ["openclaw", "shared-chats", "permissions"]
titleEn: "OpenClaw 2026.12.4 limits whose permissions a shared task can resume with"
titleZh: "OpenClaw 2026.12.4 收紧群聊任务重启后的权限"
editorial: {"score": 67, "tier": "standard", "audience": "core"}
published: "2026-12-07T10:00:28+08:00"
sources: [{"title": "openclaw 2026.12.4", "url": "https://github.com/openclaw/openclaw/releases/tag/v2026.12.4"}]
---
<p lang="zh-CN">OpenClaw 2026.12.4 于 2026 年 12 月 7 日发布（UTC），改了共享会话的任务恢复规则。重启后，如果系统没有保存原请求人的身份，而且已有其他人加入会话，中断的任务就不会再借用会话所有者的权限继续执行。</p>

<p lang="en">OpenClaw 2026.12.4, released December 7, 2026 UTC, changes how interrupted tasks recover in shared sessions. After a restart, if OpenClaw has no record of who requested the task and another person has joined the session, the task no longer falls back to the session owner’s permissions.</p>

<p lang="zh-CN">如果团队共用一个群聊助手，升级时可以先核对两点：恢复时能否识别原请求人，以及中断任务所在的会话是否已有其他成员加入。记录恢复结果时，把任务有没有继续和继续时用了谁的权限分开看。发行说明明确了这两个条件同时满足时的权限规则，未说明任务随后会暂停、结束还是等待处理。</p>

<p lang="en">If your team shares an OpenClaw assistant, check whether it can identify the original requester during recovery and whether anyone else has joined the interrupted task’s session. When reviewing recovery, record whether the task continued and, if it did, whose permissions it used. The release notes specify the permission rule when both conditions apply and leave open whether the task pauses, ends, or waits for intervention.</p>
