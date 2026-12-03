---
category: "agents"
summaryEn: "Resident’s demos trace what a 1.7B model does with local files, a JavaScript sandbox, web search, and a connected GitHub account."
summaryZh: "Resident 的演示让人看清哪些任务在手机上就能做，哪些需要联网，以及开 PR 为什么还要连接 GitHub。"
tags: ["ios", "local-models", "github"]
titleEn: "How a 1.7B model on an iPhone opened a pull request"
titleZh: "iPhone 上的 1.7B 模型开了个 PR，工具做了哪些活？"
type: "insights"
version: "Resident project demos with LFM3 1.7B"
verified: "2026-12-03"
status: "current"
tested: false
editorial: {"score": 81, "tier": "standard", "audience": "core"}
published: "2026-12-03T12:06:39+08:00"
sources: [{"title": "Show HN: Resident – another Local LLM app (that tries not to suck)", "url": "https://getresident.app/"}]
---
<p lang="zh-CN">Resident 的项目页展示了一次改代码的任务。运行在 iPhone 上的 LFM3 1.7B 借助工具克隆了 Resident 自己的仓库，在 964 个文件里定位到设置上限的那一行，改完后通过已连接的 GitHub 创建了 PR #5。项目方报告这次任务共调用了九次工具。模型在手机上运行，工具负责仓库操作，GitHub 则接收供人审阅的改动。</p>

<p lang="en">In one run shown on Resident’s project page, LFM3 1.7B ran on an iPhone and used tools to clone Resident’s own repository, find the line that set a limit among 964 files, and edit it. The connected GitHub account was used to open PR #5. The project reports nine tool calls for that run. The model ran on the phone, the tools handled the repository operations, and GitHub hosted the change for review.</p>

<p lang="zh-CN">如果你想先试本地任务，可以从「文件」App 可见的工作文件夹里选一份文档，让 Resident 查找或编辑内容。日期计算是另一个小任务。项目页展示了模型调用设备上的 JavaScript 沙箱算出距新年还有几天。这个沙箱无法访问网络或文件。搜索和读取网页需要联网，开 PR 还要连接 GitHub。这些例子来自项目方展示，能看出各项工具承担了什么，成功率仍需更多运行记录。<a href="https://getresident.app/">Resident 项目页</a></p>

<p lang="en">For a small local task, start with a document in Resident’s working folder, which is visible in the Files app, and ask it to find or edit something. Date arithmetic is another option. The project page shows the model using an on-device JavaScript sandbox to work out how many days were left until New Year. That sandbox has no access to the network or your files. Searching and reading the web requires an internet connection, and opening a PR also requires a GitHub connection. The project’s examples show what each tool does. Estimating reliability would take more runs. <a href="https://getresident.app/">Resident project page</a></p>
