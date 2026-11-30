---
category: "open-source"
summaryEn: "The terminal app links each request to its reply within one Claude Code session. Its status labels can be wrong, so the linked reply is where to verify the work."
summaryZh: "这个终端应用在同一个 Claude Code 会话里逐条关联请求和回复。状态标签可能出错，点回对应回复才能确认实际交付。"
tags: ["claude-code", "terminal"]
titleEn: "clued tracks which requests Claude Code has answered"
titleZh: "clued 帮你找出 Claude Code 同一会话里还没答的请求"
editorial: {"score": 75, "tier": "standard", "audience": "core"}
published: "2026-11-30T09:30:39+08:00"
sources: [{"title": "haytham-breaka/clued", "url": "https://github.com/haytham-breaka/clued"}]
---
<p lang="zh-CN">Claude Code 正在处理一个长任务时，你可以在 clued 里接着发下一条请求。Haytham Breaka 的终端应用以无头模式运行 Claude Code，在同一会话里为每条请求显示状态，并把回复关联到对应的请求。任务结束后，你可以先找还在处理或等你补充信息的那一条。</p>

<p lang="en">While Claude Code is working on a long task, clued lets you send the next request. Haytham Breaka’s terminal app runs Claude Code in headless mode, tracks each request within the same session, and links replies to the requests they answer. When a task finishes, you can see which other requests are still in progress or waiting for your input.</p>

<p lang="zh-CN">状态依赖 Claude 自己打的标签。项目 README 提到，完成的任务可能被标成等待，追问也可能被标成完成。合并代码前，可以点回对应回复核对 Claude 实际交付了什么。部分依赖 Claude Code 原生交互界面的命令也无法在无头模式里运行。项目报告的一次评估显示，会话开销约增加 9%，发现漏答并追问时还会多一轮。这个数字来自较早的评估。<a href="https://github.com/haytham-breaka/clued">项目 README</a></p>

<p lang="en">The status depends on tags Claude adds itself. The README says a finished task can show up as waiting, and a follow-up question can be marked complete. Before merging code, open the linked reply to check what Claude actually delivered. Some commands that depend on Claude Code’s interactive interface are also unavailable in headless mode. An earlier evaluation reported about 9% overhead per session, plus an extra turn when clued asks again for a missing reply. <a href="https://github.com/haytham-breaka/clued">Project README</a></p>
