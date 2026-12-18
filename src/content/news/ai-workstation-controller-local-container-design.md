---
category: "open-source"
summaryEn: "A Windows local-assistant project describes its development-PC setup and its use of isolated Docker containers, with clean-machine installation still untested."
summaryZh: "一个 Windows 本地助手项目记录了开发机上的组件组合和 Docker 容器隔离设计，干净电脑安装仍未测试。"
tags: ["local-ai", "windows", "containers"]
titleEn: "A local Windows assistant uses containers for its execution environments"
titleZh: "一个 Windows 本地助手用容器隔离任务执行环境"
editorial: {"score": 65, "tier": "standard", "audience": "core"}
published: "2026-12-18T22:00:42+08:00"
sources: [{"title": "sarkarinn/AI-Workstation-Controller", "url": "https://github.com/sarkarinn/AI-Workstation-Controller"}]
---
<p lang="zh-CN">AI Workstation Controller 的作者在一台 Windows 10、GTX 1080 8 GB 开发机上，把本地模型与两个隔离执行环境组合成桌面助手。项目 README 将这两个环境称作「VM」，随后澄清它们实际是 Docker 容器，而非完整虚拟机。</p>

<p lang="en">On a Windows 10 development PC with an 8 GB GTX 1080, the author of AI Workstation Controller has combined a local model with two isolated execution environments for a desktop assistant. The project README calls the environments “VMs,” then clarifies that they are Docker containers rather than full virtual machines.</p>

<p lang="zh-CN">按照作者截至 2026 年 12 月 17 日的说明，容器默认不能互相访问或联网，也不能访问用户文件，AWC Outputs 文件夹除外；模型通过 llama.cpp 运行。作者称项目在开发机上可用，但尚未测试在干净电脑上的安装，因此这是一份项目设计记录，而不是通用硬件兼容性结论。项目入口在 <a href="https://github.com/sarkarinn/AI-Workstation-Controller">GitHub</a>。</p>

<p lang="en">In the author’s status update dated December 17, 2026, the containers cannot reach each other or the internet by default, and cannot access user files apart from the AWC Outputs folder; the model runs through llama.cpp. The author says the project works on the development PC but has not been installed on a clean machine, so this is a record of the project’s design rather than a general hardware compatibility result. The project is on <a href="https://github.com/sarkarinn/AI-Workstation-Controller">GitHub</a>.</p>
