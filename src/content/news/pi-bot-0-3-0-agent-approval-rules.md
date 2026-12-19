---
category: "agents"
summaryEn: "Pi Bot 0.3.0 reduces approval prompts for sandboxed, reversible actions while retaining confirmation for actions such as spending money and irreversible deletion. Users can tighten the rules globally or per bot."
summaryZh: "Pi Bot 0.3.0 减少了沙箱内可撤回操作的审批提示，花钱和不可恢复的删除等操作仍需逐次确认；用户也可全局或按 Bot 收紧权限。"
tags: ["pi-bot", "ai-agents", "permissions", "sandbox", "windows"]
titleEn: "Pi Bot 0.3.0 reduces approval prompts for reversible sandboxed work"
titleZh: "Pi Bot 0.3.0 减少沙箱内可撤回操作的审批提示"
editorial: {"score": 71, "tier": "standard", "audience": "core"}
published: "2026-12-19T14:00:48+08:00"
sources: [{"title": "Pi Bot v0.3.0", "url": "https://github.com/pibotspace/PiBot/releases/tag/v0.3.0"}]
---
<p lang="zh-CN">Pi Bot 0.3.0 调整了本地 Agent 的默认审批规则：命令在沙箱中运行且改动可撤回时，不再逐条请求确认；只读查看工作文件夹外的文件也不询问，但该命令不能联网。对希望减少操作中断的用户来说，这意味着一部分步骤会直接执行。</p>

<p lang="en">Pi Bot 0.3.0 changes the default approval rules for local agents. Commands running in a sandbox with reversible changes no longer require confirmation for every step. Read-only access to files outside the working folder also proceeds without a prompt, provided the command cannot access the network. That means some steps will run without interrupting the user.</p>

<p lang="zh-CN">根据发布说明，命令需要离开沙箱时，Pi Bot 会按操作类型判断权限：安装依赖或运行测试等操作可以选择以后始终允许；向外发送内容、花钱和执行无法恢复的删除仍会每次询问。用户可以在「设置 › 权限」中收紧规则，也可以单独收紧某个 Bot 的权限。审批卡现在会说明操作、询问原因和是否可撤回。</p>

<p lang="en">According to the release notes, when a command needs to leave the sandbox, Pi Bot considers what it will do. Users can choose to always allow actions such as installing dependencies or running tests, while sending content externally, spending money and irreversible deletion still require confirmation each time. Rules can be tightened under Settings › Permissions, either globally or for an individual bot. Approval cards now explain the action, why permission is requested and whether it can be reversed.</p>

<p lang="zh-CN">Windows 用户还有新的命令隔离选择：支持 WSL2 时，Bot 可在其中运行命令，并安装 Python、Node、npm、Git 和 curl；无法启用 WSL2 时，发布说明称可使用 Windows Sandbox，首次需要确认管理员提示。项目称两种方式都只允许写入工作文件夹，网络访问也仅限允许的网站。这些是项目公布的行为，实际隔离效果尚未在本文中测试。</p>

<p lang="en">Windows users also get new command isolation options. Where WSL2 is available, bots can run commands inside it, with Python, Node, npm, Git and curl installed. Where WSL2 cannot be enabled, the release notes say Windows Sandbox can be used after an initial administrator prompt. The project says both options restrict writes to the working folder and network access to allowed sites. These are the project's stated behaviors; their isolation has not been tested for this article.</p>
