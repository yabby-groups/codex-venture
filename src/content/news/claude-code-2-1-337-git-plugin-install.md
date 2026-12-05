---
category: "coding"
summaryEn: "The terminal now accepts SSH-style and HTTPS Git addresses and owner/repo shorthand. Check the repository owner and plugin contents before installing."
summaryZh: "终端现在接受 SSH、HTTPS 地址和 owner/repo 简写。收到转发链接时，安装前可以先核对仓库归属和插件内容。"
tags: ["claude-code", "git", "plugins"]
titleEn: "Claude Code can now install plugins directly from Git repositories"
titleZh: "Claude Code 现在能用 Git 仓库地址直接装插件"
editorial: {"score": 71, "tier": "standard", "audience": "core"}
published: "2026-12-05T12:00:21+08:00"
sources: [{"title": "v2.1.337", "url": "https://github.com/anthropics/claude-code/releases/tag/v2.1.337"}]
---
<p lang="zh-CN">同事发来一个插件仓库地址，现在可以直接交给 Claude Code 终端里的 <code>/plugin install</code>。Anthropic 于 12 月 4 日发布的 v2.1.337 支持以 <code>git@</code> 或 <code>https://</code> 开头的地址，也接受 <code>owner/repo</code> 简写。按发布说明，插件装好后立即可用。</p>

<p lang="en">When a teammate sends you a plugin repository, you can now pass its address directly to <code>/plugin install</code> in the Claude Code terminal. Anthropic’s December 4 release, v2.1.337, accepts <code>git@</code> and <code>https://</code> addresses as well as <code>owner/repo</code> shorthand. The release notes say the plugin is available immediately after installation.</p>

<p lang="zh-CN">粘贴前先打开仓库，核对地址里的所有者和仓库名是否与对方所说的一致，再看仓库里的插件说明和文件。尤其是社区转发的链接，仓库名相似时，所有者是区分上游项目和他人分支的一个直接线索。</p>

<p lang="en">Before pasting the address, open the repository and check that the owner and repository name match what the sender described. Then review the plugin’s documentation and files. When a link has been passed around and several repositories have similar names, the owner is a quick way to tell the upstream project from someone else’s fork.</p>
