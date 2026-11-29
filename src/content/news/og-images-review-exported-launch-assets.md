---
category: "coding"
summaryEn: "The og-images project uses real app screens to make launch assets. Its documented workflow puts a file check between export and handoff."
summaryZh: "og-images 用真实应用界面制作发布素材，并把文件检查放在导出和交付之间。"
tags: ["claude-code", "launch-assets"]
titleEn: "Review the exported launch images before calling them done"
titleZh: "发布图导出后，再检查一遍成品"
type: "insights"
version: "README scope: macOS, Claude Code 2.1.275+, Node.js 20+"
verified: "2026-11-30"
status: "current"
tested: false
editorial: {"score": 59, "tier": "standard", "audience": "core"}
published: "2026-11-30T04:02:18+08:00"
sources: [{"title": "My coding agent kept saying \"done\" on images it never looked at", "url": "https://github.com/abdiraimov-otabek/claude-code-og-image-skill"}]
---
<p lang="zh-CN">给应用做发布图时，Otabek Abdiraimov 的 og-images 把真实界面当作原料。项目文档列出三种成品：链接预览图、Product Hunt 图集和 X 封面，并展示了 Halo 和 Shedi 两款 Mac 应用的链接预览示例。按文档要求，开始前要准备应用图标，以及至少一张真实界面截图或获取截图的方式。</p>

<p lang="en">Otabek Abdiraimov’s og-images starts with the app’s actual interface. The project documentation lists three outputs: a link preview, a Product Hunt gallery, and an X header. It shows sample link cards for two Mac apps, Halo and Shedi. To get started, the documentation calls for an app icon and at least one real screenshot or a way to capture one.</p>

<p lang="zh-CN">README 把文件检查安排在导出之后、交付之前。这个顺序可以直接用在自己的发布流程里：让 Agent 交付最终文件，打开每张导出图，确认关键界面和文字仍然可读。文档摘录只说明了工具会检查文件，具体检查项目仍待确认。本文依据项目文档撰写，未运行该工具。<a href="https://github.com/abdiraimov-otabek/claude-code-og-image-skill">项目仓库</a></p>

<p lang="en">The README puts file checks after export and before handoff. You can use that sequence in your own release workflow: have the agent deliver the final files, then open each export and check that the important interface elements and text are still readable. The documentation excerpt confirms a file-checking step and leaves its exact scope open. This article is based on the project docs. We did not run the tool. <a href="https://github.com/abdiraimov-otabek/claude-code-og-image-skill">Project repository</a></p>
