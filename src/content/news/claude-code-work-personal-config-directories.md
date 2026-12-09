---
category: "coding"
summaryEn: "Give each account its own Bash alias, then check which hooks still read or write under ~/.claude."
summaryZh: "给工作和个人账号各设一个 Bash 别名，再找出仍然读写 ~/.claude 的 hooks。"
tags: ["claude-code", "bash", "hooks"]
titleEn: "Keep work and personal Claude Code logins in separate directories"
titleZh: "给工作和个人 Claude Code 账号各用一个配置目录"
blocks: [{"code": "mkdir -p \"$HOME/.claude-profiles/personal\" \"$HOME/.claude-profiles/work\"\nalias claude-personal='CLAUDE_CONFIG_DIR=\"$HOME/.claude-profiles/personal\" claude'\nalias claude-work='CLAUDE_CONFIG_DIR=\"$HOME/.claude-profiles/work\" claude'", "file": "", "kind": "code", "language": "bash", "title": {"en": "Two Bash aliases for Claude Code", "zh": "给 Claude Code 建两个 Bash 别名"}}]
type: "tutorials"
version: "Claude Code with CLAUDE_CONFIG_DIR, as described on 2026-12-08"
verified: "2026-12-09"
status: "current"
tested: false
editorial: {"score": 74, "tier": "standard", "audience": "core"}
published: "2026-12-09T16:05:32+08:00"
sources: [{"title": "Running three Claude Code accounts at once, and the terminal I built for it", "url": "https://dev.to/mouz_ramzan_a9fe7a99cd99e/running-three-claude-code-accounts-at-once-and-the-terminal-i-built-for-it-4m59"}]
---
<p lang="zh-CN">在已安装 Claude Code 的机器上打开两个 Bash 会话，在两个会话里都粘贴下方命令，或让两个会话都加载含有这些别名的 Bash 启动文件。别名用 <code>CLAUDE_CONFIG_DIR</code> 给两次启动指定不同的配置目录。在一个会话运行 <code>claude-work</code> 并登录工作账号，在另一个运行 <code>claude-personal</code> 并登录个人账号。退出各自的 Claude Code 会话后，用原来的别名重新启动。按 Mouz Ramzan 12 月 8 日记录的用法，<code>claude-work</code> 应仍登录工作账号，<code>claude-personal</code> 应仍登录个人账号。</p>

<p lang="en">On a machine with Claude Code installed, open two Bash sessions. Paste the commands below into both sessions, or have both load a Bash startup file that defines the aliases. The aliases use <code>CLAUDE_CONFIG_DIR</code> to give each launch its own configuration directory. Run <code>claude-work</code> in one session and sign in to your work account. Run <code>claude-personal</code> in the other and sign in to your personal account. Quit both Claude Code sessions and relaunch each with the same alias. In the setup Mouz Ramzan described on December 8, <code>claude-work</code> should still be signed in to your work account and <code>claude-personal</code> to your personal account.</p>

<p lang="zh-CN">要给工作环境装插件，就在 <code>claude-work</code> 启动的会话里装。Ramzan 观察到，插件随配置目录走。再检查 hooks 及其调用的脚本，看看有没有直接读写 <code>~/.claude</code>。只要路径写死，两个会话就可能碰到同一个文件。对于本来就该随账号分开的文件，让脚本从 <code>CLAUDE_CONFIG_DIR</code> 取路径，并确认它在两种启动方式下分别落到对应目录。</p>

<p lang="en">Install work plugins from a session started with <code>claude-work</code>. Ramzan found that plugins follow the configuration directory. Then check your hooks and the scripts they call for direct reads or writes under <code>~/.claude</code>. A hard-coded path can send both sessions to the same file. For files that should follow the account, build the path from <code>CLAUDE_CONFIG_DIR</code> and check where each alias sends it.</p>

<p lang="zh-CN">原文摘录未注明 Claude Code 版本，本站未运行验证。<a href="https://dev.to/mouz_ramzan_a9fe7a99cd99e/running-three-claude-code-accounts-at-once-and-the-terminal-i-built-for-it-4m59">Ramzan 的原文</a></p>

<p lang="en">The available excerpt gives no Claude Code version, and Codex Venture did not run the commands. <a href="https://dev.to/mouz_ramzan_a9fe7a99cd99e/running-three-claude-code-accounts-at-once-and-the-terminal-i-built-for-it-4m59">Ramzan’s original write-up</a></p>
