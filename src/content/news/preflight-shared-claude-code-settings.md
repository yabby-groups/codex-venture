---
category: "coding"
summaryEn: "Kiran Chanda built Preflight to help developers see what their coding agent loads. His examples point to two checks when adopting shared Claude Code settings: where duplicate skills come from and what the settings enable."
summaryZh: "Kiran Chanda 用 Preflight 盘点编码 Agent 的加载项。他的例子给接手 Claude Code 配置的开发者两个检查点：同名 skill 的来源，以及共享配置启用的 hook 和权限。"
tags: ["claude-code", "preflight", "agent-configuration"]
titleEn: "What comes along when you copy Claude Code settings"
titleZh: "复制 Claude Code 配置时，还会带进来什么"
type: "insights"
version: "Preflight author write-up, 2026-11-27"
verified: "2026-11-29"
status: "current"
tested: false
editorial: {"score": 74, "tier": "standard", "audience": "core"}
published: "2026-11-29T12:03:47+08:00"
sources: [{"title": "Show HN: Preflight CLI – a localscanner for AI coding agent skills", "url": "https://deepwissen.com/articles/why-i-built-preflight"}]
---
<p lang="zh-CN">同事发来一份能用的 <code>.claude/settings.json</code>，复制时也可能带进一条启动 hook，或沿用一项你原本没打算开启的权限。这是 Kiran Chanda 在 2026 年 11 月 27 日的作者文章中给出的场景。他把 Preflight 设计成一个本地命令行工具，用来盘点编码 Agent 会加载的内容。<a href="https://deepwissen.com/articles/why-i-built-preflight">Preflight 作者文章</a></p>

<p lang="en">Copying a teammate’s working <code>.claude/settings.json</code> can also bring along a startup hook or a permission you never meant to enable. Kiran Chanda uses that example in his November 27, 2026 write-up. He designed Preflight as a local command-line tool for inventorying what a coding agent loads. <a href="https://deepwissen.com/articles/why-i-built-preflight">Preflight author’s write-up</a></p>

<p lang="zh-CN">检查时值得看一眼文件来自哪里。项目目录和用户主目录里可能各有一份同名 skill，仅凭名称很难判断 Claude Code 用的是哪份。接手仓库时，可以先用 Preflight 辅助盘点 skill、插件和 hook，核对同名 skill 的来源，再打开共享配置，查看启动时会调用什么，以及配置授予了哪些权限。</p>

<p lang="en">Check where each file comes from. A skill with the same name can exist in both the project directory and your home directory, so its name alone tells you little about which copy Claude Code uses. When taking over a repository, you can use Preflight to help inventory skills, plugins, and hooks. Check the source of any duplicate skill, then open the shared settings file to see what runs at startup and which permissions it grants.</p>

<p lang="zh-CN">这篇介绍依据 Chanda 的文章。实际扫描覆盖哪些配置、能识别多少问题，仍需独立测试。</p>

<p lang="en">This account draws on Chanda’s write-up. Which configurations the scanner covers and how reliably it detects problems remain open to independent testing.</p>
