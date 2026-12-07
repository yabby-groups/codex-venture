---
category: "open-source"
summaryEn: "The CPU inference engine lists two low-bit Bonsai 27B options and offers an OpenAI-compatible API. The project's memory figures lack a per-variant breakdown in the available documentation."
summaryZh: "这款 CPU 推理工具列出了两种低比特 Bonsai 27B 选项，并提供 OpenAI 兼容接口。现有资料没有列出各选项分别需要多少内存。"
tags: ["local-inference", "apple-silicon", "bonsai"]
titleEn: "cpurun27 serves Bonsai 27B on an Apple Silicon CPU"
titleZh: "cpurun27 用 Apple Silicon 的 CPU 提供 Bonsai 27B 推理服务"
editorial: {"score": 76, "tier": "standard", "audience": "core"}
published: "2026-12-08T02:00:37+08:00"
sources: [{"title": "RiwRiwara/cpurun27", "url": "https://github.com/RiwRiwara/cpurun27"}]
---
<p lang="zh-CN">cpurun27 为 Apple Silicon 的 Mac 提供预编译包，让 PrismML 的低比特 Bonsai 模型在 CPU 上运行。仓库列出了 <code>27b</code> 和 <code>27b-1bit</code> 两个选项。README 给出的 4.3 至 7.2 GB 是项目方报告的内存范围，现有摘录没有把数值逐一对应到这两个选项，也没有给出对应的上下文长度。</p>

<p lang="en">cpurun27 provides a prebuilt package for Apple Silicon Macs and runs PrismML's low-bit Bonsai models on the CPU. The repository lists two 27B options, <code>27b</code> and <code>27b-1bit</code>. The README gives a project-reported memory range of 4.3 to 7.2 GB. The available excerpts don't tie those figures to individual variants or give the corresponding context lengths.</p>

<p lang="zh-CN">模型权重需要另行下载。服务启动后，文档给出的本机聊天页面是 <code>http://127.0.0.1:8080</code>，也可以通过 OpenAI 兼容接口接入客户端。本稿依据仓库文档，未在 Mac 上实测内存占用、首字延迟或生成速度。<a href="https://github.com/RiwRiwara/cpurun27">项目仓库</a></p>

<p lang="en">The model weights are a separate download. Once the server is running, the documented local chat page is at <code>http://127.0.0.1:8080</code>, and clients can connect through an OpenAI-compatible API. This article draws on the repository documentation. Memory use, time to first token, and generation speed were not tested on a Mac. <a href="https://github.com/RiwRiwara/cpurun27">Project repository</a></p>
