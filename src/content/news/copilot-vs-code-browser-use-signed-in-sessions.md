---
category: "coding"
summaryEn: "Browser Use can check navigation or capture screenshots in an existing Chrome or Edge session. VS Code’s integrated browser also adds a preview for HTML in remote workspaces."
summaryZh: "Browser Use 预览可沿用 Chrome 或 Edge 的登录会话检查导航、截图。远程工作区里的 HTML 则可直接用 VS Code 集成浏览器预览。"
tags: ["github-copilot", "vs-code", "browser-use"]
titleEn: "Copilot in VS Code can preview pages in your signed-in browser session"
titleZh: "VS Code 里的 Copilot 可以沿用已登录的浏览器会话检查页面"
editorial: {"score": 84, "tier": "standard", "audience": "core"}
published: "2026-12-05T16:00:22+08:00"
sources: [{"title": "GitHub Copilot in VS Code, November 2026 releases", "url": "https://blog.github.com/changelog/2026-12-04-github-copilot-in-visual-studio-code-november-2026-releases"}]
---
<p lang="zh-CN">改完登录后的页面，可以让 VS Code 里的 Copilot 用你已经登录的 Chrome 或 Edge 检查导航、截取页面。GitHub 12 月 4 日发布的更新汇总把这项能力称为 Browser Use，目前处于预览。站点访问仍由你批准，登录和敏感步骤也由你亲自完成。</p>

<p lang="en">After changing a page behind a login, you can ask Copilot in VS Code to check navigation or take a screenshot in a Chrome or Edge session where you’re already signed in. GitHub’s December 4 changelog calls the feature Browser Use and lists it as a preview. You approve site access and handle sign-in and sensitive steps yourself.</p>

<p lang="zh-CN">按 GitHub 的说明，试用需要安装 GitHub Copilot 浏览器扩展，让 VS Code 能从 PATH 找到 Node.js 22 或更高版本，并开启 chat.agentHost.browserUse.enabled、重启 VS Code。随后在本地 Copilot harness 会话中输入 /plugin enable browser-use。</p>

<p lang="en">GitHub’s setup requires the GitHub Copilot browser extension and Node.js 22 or later on PATH. Enable chat.agentHost.browserUse.enabled, restart VS Code, then enter /plugin enable browser-use in a local Copilot harness session.</p>

<p lang="zh-CN">如果要看的只是 SSH、WSL 或 Dev Container 中的 HTML 文件，VS Code 的集成浏览器提供了另一个入口。开启 workbench.browser.enableRemoteProxy 后，在资源管理器中右键选择 Open in Integrated Browser，页面和资源可从受信任的远程目录加载，无需先把文件复制到本地。<a href="https://blog.github.com/changelog/2026-12-04-github-copilot-in-visual-studio-code-november-2026-releases">GitHub 更新日志</a></p>

<p lang="en">For an HTML file in an SSH, WSL, or Dev Container workspace, use VS Code’s integrated browser. Enable workbench.browser.enableRemoteProxy, then right-click the file in Explorer and choose Open in Integrated Browser. The page and its resources load from trusted remote folders without a local copy. <a href="https://blog.github.com/changelog/2026-12-04-github-copilot-in-visual-studio-code-november-2026-releases">GitHub changelog</a></p>
