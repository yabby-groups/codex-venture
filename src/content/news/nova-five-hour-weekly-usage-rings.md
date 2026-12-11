---
category: "open-source"
summaryEn: "Nova puts five-hour and weekly usage side by side, with reset times on hover to help you decide when to start a long coding task."
summaryZh: "Nova 用内外两环同时显示 5 小时和周额度用量，悬停可看重置时间，方便决定何时开长任务。"
tags: ["nova", "coding-agents", "usage-limits"]
titleEn: "Nova shows which usage limit is closer before a long coding task"
titleZh: "开长任务前，用 Nova 看是 5 小时额度紧，还是周额度紧"
type: "open-source"
version: "README usage display reviewed 2026-12-10 UTC"
verified: "2026-12-11"
status: "current"
tested: false
project: "12e8416007f8b009dbc790d142239edba4046502b8879babb1d13e404e7de2e6"
editorial: {"score": 70, "tier": "standard", "audience": "core"}
published: "2026-12-11T08:00:10+08:00"
sources: [{"title": "joezhuo2/nova", "url": "https://github.com/joezhuo2/nova"}]
---
<p lang="zh-CN">准备开一个长编码任务时，Nova 底栏的两个环能帮你看出哪个额度窗口更紧。按项目 README 的说明，内环是 5 小时窗口，外环是周窗口。用量超过 60%、75% 和 90% 时，环会依次变黄、浅橙和红色。鼠标悬停可查看各项额度的重置时间。</p>

<p lang="en">Before starting a long coding task, Nova’s two status-bar rings show which usage window is closer to its limit. According to the project README, the inner ring tracks the five-hour window and the outer ring tracks the weekly one. Each ring turns yellow, pale orange, then red as usage passes 60%, 75%, and 90%. Hover to see when each limit resets.</p>

<p lang="zh-CN">如果内环已经变红、5 小时窗口又快重置了，可以先做一小段，等重置后再开长任务。如果外环才是紧的那个，就看周额度的重置时间再排活。这个判断只适用于 Nova 界面里显示的额度。项目采用 MIT 许可证，README 将下载入口指向 Releases。本文依据项目文档，未运行验证。<a href="https://github.com/joezhuo2/nova">Nova 项目仓库</a></p>

<p lang="en">If the inner ring is red and the five-hour window resets soon, you could tackle a small piece now and start the longer run after the reset. If the outer ring is tighter, plan around the weekly reset. That judgment applies to the limits Nova displays. The project uses the MIT license, and its README points to Releases for downloads. This write-up is based on the documentation. We did not run Nova. <a href="https://github.com/joezhuo2/nova">Nova repository</a></p>
