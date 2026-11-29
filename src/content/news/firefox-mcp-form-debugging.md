---
category: "coding"
summaryEn: "Mozilla’s Firefox MCP lets a coding assistant submit a form and inspect network requests and console messages in the same browser. That can save a round of copying logs when a local form appears to do nothing."
summaryZh: "Mozilla 的 Firefox MCP 让编程助手在同一个浏览器里提交表单、查看网络请求和控制台。本地表单点了没反应时，可以少一次手动复制日志的往返。"
tags: ["firefox", "mcp", "web-development", "debugging"]
titleEn: "Firefox MCP lets your coding assistant check what happened after Submit"
titleZh: "表单点了没反应，Firefox MCP 让编程助手查看请求和报错"
type: "insights"
version: "Firefox 100+ / Node.js 20.19.0+"
verified: "2026-11-30"
status: "current"
tested: false
editorial: {"score": 69, "tier": "standard", "audience": "core"}
published: "2026-11-30T06:02:05+08:00"
sources: [{"title": "Mozilla/Firefox-MCP", "url": "https://github.com/mozilla/firefox-mcp"}]
---
<p lang="zh-CN">本地开发页面上的表单点了「提交」却没反应，可以让同一个编程助手在 Firefox 里提交一次，再报告浏览器有没有发出请求、如果收到响应，状态码是多少，以及控制台有没有报错。Mozilla 的 Firefox MCP 在同一套工具里提供了表单操作、网络请求检查和控制台查看，省去了手动把这些信息贴回对话的步骤。</p>

<p lang="en">When clicking Submit on a local development page appears to do nothing, you can ask the same coding assistant to submit the form once in Firefox and report whether the browser sent a request, what status code came back if there was a response, and whether the console logged an error. Mozilla’s Firefox MCP brings form interaction, network inspection, and console access together, so you can skip copying those details into the chat by hand.</p>

<p lang="zh-CN">如果你改完表单后经常要重新点一遍，再切到网络面板找对应的请求，这种接法尤其值得考虑。有没有观察到请求，能帮你决定先查提交逻辑，还是沿着请求继续查。如果接口返回了错误状态码，可以把它和同一次提交时的控制台信息放在一起看，再决定去读哪段代码。</p>

<p lang="en">The setup is worth considering if you often retest a form after an edit and then switch to the Network panel to find the matching request. Whether a request appears can help you decide where to start looking. If the endpoint returns an error status, check it alongside any console messages from the same submission before deciding which code to read.</p>

<p lang="zh-CN">Mozilla 的 README 说明，Firefox MCP 通过 Selenium WebDriver 使用 WebDriver BiDi 控制浏览器，要求 Node.js 20.19.0 或更高版本，以及 Firefox 100 或更高版本。本文依据项目文档撰写，表单场景是示例，未实际运行。<a href="https://github.com/mozilla/firefox-mcp">Mozilla 官方仓库</a></p>

<p lang="en">Mozilla’s README says Firefox MCP controls the browser via WebDriver BiDi using Selenium WebDriver. It lists Node.js 20.19.0 or later and Firefox 100 or later as requirements. This article draws on the project documentation, and the form scenario is an untested example. <a href="https://github.com/mozilla/firefox-mcp">Mozilla’s official repository</a></p>
