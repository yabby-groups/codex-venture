---
category: "coding"
summaryEn: "A personal dotfiles repository can now carry Copilot skills, agents, and instructions into cloud sessions across projects. Syncing must be enabled in cloud settings."
summaryZh: "个人 dotfiles 仓库现在可以把 Copilot 的 skills、agents 和指令带入跨项目的云端会话；使用前需在云端设置中启用同步。"
tags: ["github-copilot", "dotfiles", "cloud-sessions"]
titleEn: "Copilot cloud sessions can now use personal dotfiles across projects"
titleZh: "把个人 Copilot 定制放进 dotfiles，跨项目云端会话都能用"
editorial: {"score": 70, "tier": "standard", "audience": "core"}
published: "2026-12-18T08:15:13+08:00"
sources: [{"title": "Customize GitHub Copilot in the cloud with dotfiles", "url": "https://blog.github.com/changelog/2026-12-17-sync-your-copilot-customizations-to-the-cloud-with-dotfiles"}]
---
<p lang="zh-CN">GitHub 于 2026 年 12 月 17 日发布更新：开发者可以通过个人 dotfiles 仓库，把自己的 skills、自定义 agents 和指令带到 GitHub Copilot 云端会话，并在不同项目和客户端之间使用，包括从 GitHub.com 或 GitHub Mobile 启动的会话。</p>

<p lang="en">On December 17, 2026, GitHub announced that developers can use a personal dotfiles repository to bring their skills, custom agents, and instructions into Copilot cloud sessions across projects and clients, including sessions started on GitHub.com or GitHub Mobile.</p>

<p lang="zh-CN">云端会读取 dotfiles 仓库中的 <code>.copilot</code> 目录，其结构与本地 <code>.copilot</code> 目录相同。此前，保存在本地 <code>~/.copilot</code> 中的个人定制只能在本地使用；仓库内定义的 skills 和 agents 虽可用于该仓库的云端会话，却不能作为个人定制跨项目使用。</p>

<p lang="en">Cloud sessions read the <code>.copilot</code> directory in the dotfiles repository, using the same structure as the local <code>.copilot</code> directory. Previously, personal customizations in <code>~/.copilot</code> were available only locally. Skills and agents defined in a project repository could be used in that repository’s cloud sessions, but did not travel with the user across projects.</p>

<p lang="zh-CN">要开启同步，在 Copilot 云端设置中选择个人 dotfiles 仓库，并启用“Sync your customizations to the cloud”。同步后的个人 skills 和自定义 agents 可在 Customize 页面的 Installed 标签中查看；从 GitHub.com 启动云端会话时，自定义 agents 也会出现在 agent 选择器中。该功能现已支持 GitHub.com 和 GitHub Enterprise Cloud，GitHub 表示 Enterprise Server 3.25 将支持它。</p>

<p lang="en">To enable syncing, select a personal dotfiles repository in Copilot cloud settings and turn on “Sync your customizations to the cloud.” Synced personal skills and custom agents appear under the Installed tab on the Customize page. Custom agents also appear in the agent picker when starting a cloud session from GitHub.com. The feature is available on GitHub.com and GitHub Enterprise Cloud; GitHub says Enterprise Server 3.25 will support it.</p>
