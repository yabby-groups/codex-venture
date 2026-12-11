---
category: "agents"
summaryEn: "Nabsun can let routine actions proceed on the first site in a task. See which steps still prompt and how switching modes clears prior approvals."
summaryZh: "Nabsun 可以自动放行任务首站点内的常规操作。跨站和上传仍需确认，切换模式可以清除先前的自动放行选择。"
tags: ["nabsun", "browser-agents", "permissions"]
titleEn: "Where Nabsun’s first-site browser permissions stop"
titleZh: "Nabsun 的浏览器 Agent 放行了首站点，哪些操作还要确认？"
type: "workflows"
version: "Nabsun permission design documented December 10, 2026"
verified: "2026-12-11"
status: "current"
tested: false
editorial: {"score": 71, "tier": "standard", "audience": "core"}
published: "2026-12-11T12:00:47+08:00"
sources: [{"title": "Your browser agent has your logins. Here's how we decide what it's allowed to do.", "url": "https://dev.to/naveen_alavilli/your-browser-agent-has-your-logins-heres-how-we-decide-what-its-allowed-to-do-2359"}]
---
<p lang="zh-CN">如果一项后台事务能在同一个已登录的网站办完，Nabsun 的「Approve routine actions」模式可以省去部分确认。项目作者 Naveen Alavilli 说，这个模式会自动放行任务首个站点内的常规操作。到了其他站点，或需要上传、在页面中执行脚本、修改文件时，助手仍会征求批准。<a href="https://dev.to/naveen_alavilli/your-browser-agent-has-your-logins-heres-how-we-decide-what-its-allowed-to-do-2359">作者的权限说明</a></p>

<p lang="en">If you can finish an admin task on one site where you’re already signed in, Nabsun’s “Approve routine actions” mode can save some prompts. Project author Naveen Alavilli says it automatically allows routine actions on the first site in a task. The assistant still asks before acting on other sites, uploading, running scripts in a page, or changing files. <a href="https://dev.to/naveen_alavilli/your-browser-agent-has-your-logins-heres-how-we-decide-what-its-allowed-to-do-2359">Alavilli’s permission write-up</a></p>

<p lang="zh-CN">在「Settings → Assistant &amp; permissions」里，如果你希望助手先读页面、提取表格或比较标签页，再由你决定是否操作，就选「Ask for approval」。读取会自动执行，点击、输入、导航等操作默认要确认。使用「Approve routine actions」前，可以先看任务是否需要到第二个网站继续，或是否涉及上传。即使大部分操作都留在首站点，这些步骤也会再次触发确认。</p>

<p lang="en">In Settings → Assistant &amp; permissions, choose “Ask for approval” if you want the assistant to read pages, extract tables, or compare tabs before you decide whether it should act. Reads run automatically, while clicks, typing, and navigation are gated by default. Before choosing “Approve routine actions,” check whether the task needs a second site or an upload. Those steps still prompt even if most of the work happens on the first site.</p>

<p lang="zh-CN">要收回先前的自动放行，可以切回「Ask for approval」。按 Alavilli 的说明，切换模式会清除之前的自动放行选择。设置里还有一个需要明确确认才能启用的「Full access」模式。启用后，工具运行时无需反复确认，已连接的外部 Agent 也适用。具体权限以作者 2026 年 12 月 10 日公开描述的设计为准。</p>

<p lang="en">To withdraw earlier automatic approvals, switch back to “Ask for approval.” Alavilli says changing modes clears prior auto-allow choices. The settings also offer “Full access,” which requires explicit confirmation to enable. Once enabled, tools run without repeat prompts, including for connected external agents. This is the behavior Alavilli documented on December 10, 2026.</p>
