---
category: "open-source"
summaryEn: "OpenPronto’s README describes checking the disk after a task and reporting failures, with local models available for keeping files on the PC."
summaryZh: "OpenPronto 的 README 描述了任务后检查磁盘和报告失败的设计，并支持使用本地模型处理文件。"
tags: ["local-ai", "agents"]
titleEn: "OpenPronto says it checks the disk after an assistant finishes a task"
titleZh: "OpenPronto 称助手完成任务后会检查磁盘并报告失败"
type: "open-source"
version: "README reviewed 2026-12-31; rename in 0.5.0"
verified: "2027-01-01"
status: "current"
tested: false
project: "bfda850ee0c5c2c84eb345a85b8223497d4635b06087c03cbe8923f094aaba1d"
editorial: {"score": 69, "tier": "standard", "audience": "core"}
published: "2027-01-01T00:00:16+08:00"
sources: [{"title": "pranavsaigandikota/OpenPronto", "url": "https://github.com/pranavsaigandikota/OpenPronto"}]
---
<p lang="zh-CN">OpenPronto 的作者把文件任务完成后的检查放进了助手设计：README 称，助手会检查磁盘并报告步骤失败，还会在高风险更改前征求确认。对于让助手整理文件或处理收据的人，这提供了一个值得关注的项目入口，但不能保证每次操作都正确。</p>

<p lang="en">OpenPronto’s author has built a post-task check into the assistant’s design: the README says it inspects the disk, reports failed steps and asks before risky changes. That makes it a project worth examining for people who want an assistant to organize files or process receipts, although it does not guarantee that every operation will be correct.</p>

<p lang="zh-CN">项目介绍称，使用本地模型时文件留在个人电脑上，助手也可处理代码并派出最多六个并行助手。README 记录了项目方自己的基准结果和失败情况；这些数字不能直接推断其他电脑上的表现。项目此前名为 Buddy AI，README 称 0.5.0 版本更名后更新会保留聊天、设置和模型。本文依据文档介绍，未运行软件。<a href="https://github.com/pranavsaigandikota/OpenPronto">查看项目</a>。</p>

<p lang="en">The project says files stay on the user’s PC when a local model is used, and that the assistant can work on code and send out up to six helpers in parallel. Its README reports the project’s own benchmark results and misses; those figures do not establish performance on other computers. Previously called Buddy AI, the app was renamed in version 0.5.0; the README says updating preserves chats, settings and models. This article is based on the documentation; the software was not run here. <a href="https://github.com/pranavsaigandikota/OpenPronto">View the project</a>.</p>
