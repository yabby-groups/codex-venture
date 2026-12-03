---
category: "coding"
summaryEn: "Cloud sessions can load plugins and mods from a repo’s `.claude/skills` directory. Check any hook that calls a shared script outside its plugin folder before moving a project to the cloud."
summaryZh: "云端会话可以加载仓库 `.claude/skills` 里的插件和 mods。迁移前，优先检查调用插件目录外共享脚本的 hook。"
tags: ["claude-code", "cloud-sessions", "hooks"]
titleEn: "Claude Code loads repo plugins in the cloud, where hook paths can block shell commands"
titleZh: "Claude Code 云端会话可加载仓库插件，越出插件目录的 hook 可能阻断 shell 命令"
editorial: {"score": 72, "tier": "standard", "audience": "core"}
published: "2026-12-03T10:00:02+08:00"
sources: [{"title": "v2.1.335", "url": "https://github.com/anthropics/claude-code/releases/tag/v2.1.335"}]
---
<p lang="zh-CN">12 月 3 日发布的 Claude Code 2.1.335 让云端会话可以加载仓库 <code>.claude/skills</code> 目录里的插件和 mods。发布说明指出，如果插件的 hook（由事件触发的操作）通过 <code>../</code> 访问插件目录之外的内容，该 hook 会在云端失败，还可能阻断 shell 命令。</p>

<p lang="en">Claude Code 2.1.335, released December 3, lets cloud sessions load plugins and mods from a repository’s <code>.claude/skills</code> directory. The release notes flag a path restriction for hooks, which run when an event fires. A hook that uses <code>../</code> to reach outside its plugin folder will fail in the cloud and can block shell commands.</p>

<p lang="zh-CN">把本地项目交给云端会话前，先检查 hook 引用的脚本最终落在哪个目录，尤其是通过 <code>../</code> 调用仓库共享脚本的地方。如果迁移后 shell 命令被阻断，也可以从这些引用查起。</p>

<p lang="en">Before moving a local project to a cloud session, check where each hook’s script path resolves, especially if it uses <code>../</code> to call a shared repository script. Those references are also a place to look if shell commands get blocked after the move.</p>
