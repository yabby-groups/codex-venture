---
category: "open-source"
summaryEn: "A Carvera C1 owner reports cutting 48 spoilboard holes in 11 minutes after an agent prepared the program. The owner gave the go-ahead, and a shared log recorded jogs from both the web interface and the agent."
summaryZh: "一位 Carvera C1 用户记录了用 Agent 准备程序、由人确认开切的一次加工。垫板上的 48 个孔用时 11 分钟，网页界面和 Agent 的点动操作都能在同一份日志里回查。"
tags: ["carvera-ai", "cnc", "mcp"]
titleEn: "An agent planned 48 CNC holes. The owner gave the go-ahead"
titleZh: "Agent 为 CNC 垫板规划了 48 个孔，开切由人决定"
type: "open-source"
version: "Makera Carvera C1 firmware 1.0.3"
verified: "2026-12-04"
status: "current"
tested: false
project: "22567ec7ee7374a1316b43111f2a44e64ccb46772e1efcb2112c653c050a890b"
editorial: {"score": 75, "tier": "standard", "audience": "adjacent"}
published: "2026-12-04T02:00:11+08:00"
sources: [{"title": "BlinkingSun/carvera-ai", "url": "https://github.com/BlinkingSun/carvera-ai"}, {"title": "Targeted research", "url": "https://makerinparadise.com/blog/carvera-ai"}]
---
<p lang="zh-CN">11 月 25 日，Maker in Paradise 的作者记录了一次 Carvera C1 的垫板加工。作者用文字描述板材，Agent 根据 Makera 的 CAD 图算出孔位，规划了绕开固定块的刀路，并生成加工程序和图纸。启动前，Agent 展示了预检结果，由作者决定是否开切。据作者记录，这次加工用 11 分钟打了 48 个孔。</p>

<p lang="en">On November 25, the author of Maker in Paradise documented a spoilboard job on a Carvera C1. The author described the sheet in plain text, and the agent used Makera’s CAD drawing to locate the holes, route the tool around an anchor block, and generate a program and drawing. The agent presented a preflight before cutting, and the author decided when to start. The author reported that the machine cut 48 holes in 11 minutes.</p>

<p lang="zh-CN">准备程序和启动加工之间有一次明确的交接，完工后还有记录可查。作者展示的活动日志把自己在网页界面上的点动和 Agent 通过 MCP 发出的点动排在同一条时间线上，两边的操作可以按顺序一起回看。</p>

<p lang="en">The handoff between preparing the program and starting the cut was explicit, and there was a record to review afterward. The activity log shown by the author put manual jogs from the web interface and the agent’s jogs over MCP on one timeline, so both sets of movements could be reviewed in order.</p>

<p lang="zh-CN">BlinkingSun 以 MIT 许可发布了 Carvera AI，项目文档列出的设备是 Makera Carvera C1，固件为 1.0.3。加工结果和启动交接来自作者的上机记录，编辑部未上机复测。<a href="https://makerinparadise.com/blog/carvera-ai">作者的加工记录</a> · <a href="https://github.com/BlinkingSun/carvera-ai">项目仓库</a></p>

<p lang="en">BlinkingSun released Carvera AI under the MIT license. The project documents the Makera Carvera C1 with firmware 1.0.3. The machining result and the handoff at startup come from the author’s account of that run. Codex Venture did not repeat it on a machine. <a href="https://makerinparadise.com/blog/carvera-ai">Author’s machining account</a> · <a href="https://github.com/BlinkingSun/carvera-ai">Project repository</a></p>
