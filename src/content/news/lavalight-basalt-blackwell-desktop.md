---
category: "open-source"
summaryEn: "The unofficial Lavalight app offers a Basalt setup entry point for Blackwell users, with system RAM still needed for experts that do not fit on the GPU."
summaryZh: "非官方工具 Lavalight 为 Blackwell 用户提供 Basalt 安装入口；放不进显存的模型专家仍需要系统内存。"
tags: ["lavalight", "basalt", "blackwell", "local-inference"]
titleEn: "Lavalight gives Blackwell users a desktop entry point to Basalt"
titleZh: "Lavalight 为 Blackwell 用户提供 Basalt 桌面安装入口"
type: "open-source"
version: "README verified 2026-12-17"
verified: "2026-12-18"
status: "current"
tested: false
project: "f32fe0a13c0b07938717000d42a13dccdceadecedbdbeefe9f012384edfc6456"
editorial: {"score": 67, "tier": "standard", "audience": "core"}
published: "2026-12-18T04:00:08+08:00"
sources: [{"title": "fabwaseem/lavalight", "url": "https://github.com/fabwaseem/lavalight"}]
---
<p lang="zh-CN">有 RTX 50 系列显卡的用户，可以用 <a href="https://github.com/fabwaseem/lavalight">Lavalight</a> 作为安装和运行 Basalt 推理引擎的入口。作者 Waseem Anjum 将它描述为桌面应用和命令行工具，可用于安装、运行和调节 Basalt；项目与 Basalt 作者没有隶属或背书关系。</p>

<p lang="en">If you have an RTX 50-series GPU, <a href="https://github.com/fabwaseem/lavalight">Lavalight</a> offers an entry point for installing and running the Basalt inference engine. Its creator, Waseem Anjum, describes it as a desktop app and CLI for installing, running and tuning Basalt; it is unofficial and is not affiliated with or endorsed by Basalt’s authors.</p>

<p lang="zh-CN">README 列出的条件是配备当前驱动的 NVIDIA Blackwell 显卡，以及 Windows 10/11 x64 或 Linux x64。运行混合专家模型时，放不进显存的专家会留在系统内存中，因此还要考虑内存容量。项目的 Releases 页面提供 Windows 安装程序和 Linux AppImage、deb 包；Lavalight 采用 MIT 许可，并从上游发行版下载独立的 Basalt 项目。这些信息来自项目文档，未经运行验证。</p>

<p lang="en">The README requires an NVIDIA Blackwell GPU with a current driver and either Windows 10/11 x64 or Linux x64. For mixture-of-experts models, Basalt keeps experts that do not fit in GPU memory in system RAM, so RAM capacity matters too. The project’s Releases page offers a Windows installer and Linux AppImage and deb packages. Lavalight is MIT-licensed and downloads the separate Basalt project from its upstream releases. These details come from the documentation and have not been tested by us.</p>
