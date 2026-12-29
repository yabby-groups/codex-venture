---
category: "open-source"
summaryEn: "A project packages local web content into Office documents; its PowerPoint racing example shows both the creative possibility and the need to manage keyboard focus."
summaryZh: "这个项目将本地网页内容打包进 Office 文档；PowerPoint 赛车示例展示了交互效果，也提醒制作者留意键盘焦点和桌面兼容性。"
tags: ["office", "powerpoint", "interactive-html"]
titleEn: "Put an interactive web page inside an Office document"
titleZh: "把交互网页放进 Office 文档：从一页赛车幻灯片开始"
editorial: {"score": 77, "tier": "standard", "audience": "core"}
published: "2026-12-30T02:00:03+08:00"
sources: [{"title": "Pachypodium-brevicaule/office-interactive-html", "url": "https://github.com/Pachypodium-brevicaule/office-interactive-html"}]
---
<p lang="zh-CN">一页 PowerPoint 也可以装下一款键盘赛车游戏：<a href="https://github.com/Pachypodium-brevicaule/office-interactive-html">Office Interactive HTML</a> 的示例提供了幻灯片、网页文件和录屏。项目 README 称，其工具可通过 Codex skill 或 Python CLI 将本地 HTML、CSS、脚本和图片打包进 PowerPoint、Excel 和 Word 文档，让兼容的 Microsoft 365 桌面版在文档内运行按钮和图表等交互内容。</p>

<p lang="en">A single PowerPoint slide can contain a keyboard-controlled racing game: <a href="https://github.com/Pachypodium-brevicaule/office-interactive-html">Office Interactive HTML</a> provides a slide deck, HTML file, and recording as an example. Its README says a Codex skill or Python CLI can bundle local HTML, CSS, scripts, and images into PowerPoint, Excel, and Word documents, allowing interactive elements such as buttons and charts to run inside compatible Microsoft 365 desktop apps.</p>

<p lang="zh-CN">这个示例也说明了分享时的一个细节：游戏需要先获得键盘焦点，放映时 PowerPoint 可能拦截方向键，因此项目使用 WASD 操作。交互依赖兼容的桌面环境；这里介绍的是项目文档和示例，尚未独立运行验证。</p>

<p lang="en">The example also illustrates a detail to consider when sharing a document: the game needs keyboard focus, and PowerPoint can intercept arrow keys during a slide show, so the project uses WASD controls. Interactivity depends on a compatible desktop environment. This account is based on the project documentation and examples; we have not independently run them.</p>
