---
category: "coding"
summaryEn: "Belay’s demonstration flags a Git hook added during dependency installation and shows how its per-step receipts and undo work."
summaryZh: "Belay 的演示标出了安装依赖时新增的 Git hook，并展示如何查看逐步变更记录和撤销指定步骤。"
tags: ["claude-code", "developer-tools", "file-changes"]
titleEn: "Belay shows the Git hook a Claude Code test run left behind"
titleZh: "测试通过之后，Belay 标出了悄悄新增的 Git hook"
type: "insights"
version: "Project documentation accessed 2026-12-29"
verified: "2026-12-29"
status: "current"
tested: false
editorial: {"score": 78, "tier": "standard", "audience": "core"}
published: "2026-12-29T08:07:57+08:00"
sources: [{"title": "I added per-step undo for Claude Code in my project, open-source", "url": "https://getbelay.dev/"}]
---
<p lang="zh-CN">安装依赖、跑完测试后，Claude Code 的回答只说测试通过；Belay 的项目演示却另外标出了新出现的 <code>.git/hooks/pre-push</code>。这个 Git hook 可以在推送前运行，因此即使测试成功，检查它为何出现也有意义。</p>

<p lang="en">After installing dependencies and running tests, Claude Code reports that the tests passed. Belay’s project demonstration separately flags a newly added <code>.git/hooks/pre-push</code>. Because a Git hook can run before a push, its appearance is worth checking even when the tests pass.</p>

<p lang="zh-CN">Belay 的项目说明称，它会在每次工具调用后记录磁盘变化，包括被修改后又恢复的文件和被 Git 忽略的文件。演示中的 <code>/belay:receipt</code> 可查看记录，<code>/belay:undo step 1</code> 可撤销指定步骤；如果文件在那之后又被修改，工具会留下该文件并指出它，供人处理。这些能力来自<a href="https://getbelay.dev/">项目说明和演示</a>，并非本站实测。</p>

<p lang="en">According to the <a href="https://getbelay.dev/">project’s description and demonstration</a>, Belay records disk changes after each tool call, including ignored files and files that were changed and then restored. The demo uses <code>/belay:receipt</code> to inspect the record and <code>/belay:undo step 1</code> to undo a particular step. If a file has changed again since then, Belay says it leaves the file alone and names it for the user. These are project claims, not an independent test.</p>
