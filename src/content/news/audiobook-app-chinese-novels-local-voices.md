---
category: "open-source"
summaryEn: "A self-hosted project generates character voices on a Windows GPU, while sending chapter text to a selected model for speaker attribution."
summaryZh: "这个自托管项目用 Windows 显卡生成角色声音，但判断台词归属时会把章节发给所选模型。"
tags: ["audiobook", "text-to-speech", "self-hosted"]
titleEn: "Make a full-cast Chinese audiobook on your GPU, with one text-sharing caveat"
titleZh: "用显卡给中文小说配上多角色声音，但章节文本仍会发给模型"
type: "open-source"
version: "README as verified 2026-12-23"
verified: "2026-12-23"
status: "current"
tested: false
project: "e586e0f2f2ed5b13a8ead138447e0de9b77be5ff89e1d753d9244976d20ccf14"
editorial: {"score": 75, "tier": "standard", "audience": "core"}
published: "2026-12-23T18:00:34+08:00"
sources: [{"title": "Mikaela0127/audiobook-app", "url": "https://github.com/Mikaela0127/audiobook-app"}]
---
<p lang="zh-CN">想把中文小说变成多人配音有声书，<a href="https://github.com/Mikaela0127/audiobook-app">audiobook-app</a> 的作者提供了一条自托管路线：导入 TXT、EPUB、DOCX、HTML 或 Markdown，由自己的 GPU 生成各角色的声音，再通过手机收听。</p>

<p lang="en">For turning a Chinese novel into a full-cast audiobook, the author of <a href="https://github.com/Mikaela0127/audiobook-app">audiobook-app</a> describes a self-hosted setup: import TXT, EPUB, DOCX, HTML, or Markdown, generate character voices on your own GPU, and listen on a phone.</p>

<p lang="zh-CN">本机生成声音不代表全部文本处理都留在本机。README 说明，判断每句话由谁说出的步骤会把各章文本发送给所选语言模型，默认使用 DeepSeek。项目面向单人使用，需要 Windows 11、至少 12GB 显存的 NVIDIA GPU，以及在电脑和手机上配置带 MagicDNS 和 HTTPS 证书的 Tailscale。以上为文档所述，尚未经本站运行验证。</p>

<p lang="en">Local voice generation does not mean all text processing stays local. The README says speaker attribution sends each chapter’s text to the language model selected by the user, with DeepSeek as the default. The single-user project requires Windows 11, an NVIDIA GPU with at least 12 GB of VRAM, and Tailscale configured with MagicDNS and HTTPS certificates on the computer and phone. These are documentation claims; we have not run the project.</p>
