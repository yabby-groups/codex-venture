---
category: "open-source"
summaryEn: "A small-model smart-home project separates cited answers and device status reads from changes that require confirmation."
summaryZh: "一个小模型智能家居项目将带引用的回答、设备状态读取和需要确认的设置修改分开处理。"
tags: ["smart-home", "local-models", "agents"]
titleEn: "A 6 GB smart-home agent asks before changing settings"
titleZh: "6 GB 显存上的智能家居助手：改设置前先确认"
editorial: {"score": 71, "tier": "standard", "audience": "core"}
published: "2027-01-01T20:00:16+08:00"
sources: [{"title": "ykai21646-cmyk/home-agent-on-6gb", "url": "https://github.com/ykai21646-cmyk/home-agent-on-6gb"}]
---
<p lang="zh-CN">用本地小模型控制智能家居时，查询和修改设备需要不同的交互。<a href="https://github.com/ykai21646-cmyk/home-agent-on-6gb">home-agent-on-6gb</a> 的作者将两者分开：项目介绍称，助手回答产品问题时提供引用、可以读取设备状态，但更改设置前需要用户确认。</p>

<p lang="en">A local smart-home assistant needs different interactions for inspecting a device and changing it. The author of <a href="https://github.com/ykai21646-cmyk/home-agent-on-6gb">home-agent-on-6gb</a> separates the two: the project says its assistant cites sources when answering product questions, reads device status and asks for confirmation before changing settings.</p>

<p lang="zh-CN">项目使用 Qwen2.5-3B-Instruct-AWQ 和 vLLM，作者报告的运行环境是配备 6 GB 显存的 RTX 3060 Laptop。README 还列出了作者的测试分数并指向结果目录；这些数字适合继续查阅，但现有材料不足以解释各项改动分别带来了多少提升。这里介绍的是项目文档，并非本站运行结果。</p>

<p lang="en">The project uses Qwen2.5-3B-Instruct-AWQ with vLLM, and the author reports running it on an RTX 3060 Laptop GPU with 6 GB of memory. The README also lists the author's test scores and points to a results directory; the available material does not establish how much each change contributed to those scores. This account is based on the project documentation, not a test run by our editors.</p>
