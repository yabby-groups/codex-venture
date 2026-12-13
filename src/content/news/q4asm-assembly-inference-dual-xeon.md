---
category: "open-source"
summaryEn: "Adil Hüsrev Tepe built a 185 KB assembly inference server for one model on a 2013 dual-socket Xeon. His speed comparison covers that setup, and the server caps concurrency at two requests."
summaryZh: "Adil Hüsrev Tepe 为一台 2013 年的双路 Xeon 写了一个 185 KB 的汇编推理服务。作者的测速限于这套配置，服务最多同时处理两条请求。"
tags: ["q4asm", "cpu-inference", "assembly"]
titleEn: "A 185 KB assembly server runs a 35B model on a 2013 Xeon machine"
titleZh: "185 KB 的汇编推理服务，在 2013 年的双路 Xeon 上跑 35B 模型"
type: "open-source"
version: "Qwen4-35B-A3B on the documented dual-socket Xeon target"
verified: "2026-12-13"
status: "current"
tested: false
project: "12fcece82f0fcb9b12f159ea8948eb09d661b29e3894f0218326663d8a6455d7"
editorial: {"score": 78, "tier": "standard", "audience": "core"}
published: "2026-12-13T08:01:00+08:00"
sources: [{"title": "adilhtepe/q4asm", "url": "https://github.com/adilhtepe/q4asm"}]
---
<p lang="zh-CN">Adil Hüsrev Tepe 为一台 2013 年的双路 Xeon 服务器写了 q4asm。按他的 README，这套完全用 x86-64 汇编编写的推理引擎和服务编译后是一个 185 KB 的静态二进制文件，专门运行 Qwen4-35B-A3B。它采用混合专家架构，也就是模型会按需调用部分专家网络。</p>

<p lang="en">Adil Hüsrev Tepe wrote q4asm for a dual-socket Xeon server from 2013. His README describes an inference engine and server written entirely in x86-64 assembly that builds into a 185 KB static binary. It targets Qwen4-35B-A3B, a mixture-of-experts model that selectively activates parts of the network.</p>

<p lang="zh-CN">Tepe 报告，在同一台服务器上使用同一个模型文件时，q4asm 的文本生成速度是 llama.cpp 的 1.5 至 2 倍。这是作者针对该配置报告的生成结果，本文未复测。服务只监听回环接口，默认只能从本机连接，最多同时处理两条请求，也不接受图片输入。<a href="https://github.com/adilhtepe/q4asm">q4asm 项目仓库与 README</a></p>

<p lang="en">Tepe reports 1.5 to 2 times the text generation speed of llama.cpp on that server with the same model file. That figure is the author’s result for this setup, and we did not reproduce it. The server listens only on the loopback interface, so clients connect locally. It handles up to two requests at once and has no image input support. <a href="https://github.com/adilhtepe/q4asm">q4asm repository and README</a></p>
