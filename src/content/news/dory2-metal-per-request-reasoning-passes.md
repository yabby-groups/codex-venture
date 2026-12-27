---
category: "open-source"
summaryEn: "A Swift and Metal project lets Mac developers choose one to four model passes per request, with text-only and language limits to consider."
summaryZh: "这个 Swift 和 Metal 项目允许 Mac 开发者按请求选择一至四轮模型计算，但只支持文本，语言能力也有边界。"
tags: ["apple-silicon", "local-inference", "swift", "metal"]
titleEn: "dory2-metal lets Mac apps choose model passes per request"
titleZh: "dory2-metal 让 Mac 应用按请求选择模型计算轮数"
editorial: {"score": 74, "tier": "standard", "audience": "core"}
published: "2026-12-27T14:00:27+08:00"
sources: [{"title": "maralski/dory2-metal", "url": "https://github.com/maralski/dory2-metal"}]
---
<p lang="zh-CN">在 Apple silicon Mac 上使用 Dory2.0-4B 时，dory2-metal 允许每个请求选择一至四轮中间层计算。项目将一轮用于快速标题、四轮用于较难问题作为示例：轮数越多，等待越长，项目方称回答也会更好，但具体任务是否受益仍需自行评估。</p>

<p lang="en">On an Apple silicon Mac, dory2-metal lets each Dory2.0-4B request choose one to four passes through the model’s middle layers. The project gives a quick title at one pass and a harder question at four as examples: more passes take longer and, its authors say, improve answers. The benefit for a particular task remains something users need to assess.</p>

<p lang="zh-CN">项目提供命令行工具、Swift 包和兼容 OpenAI、Anthropic 及 Ollama 接口的服务器。它只处理文本，不提供图像、音频或嵌入功能；README 引述的 NVIDIA 模型卡只将英语列为支持语言，使用中文时需要留意准确性。这是基于<a href="https://github.com/maralski/dory2-metal">项目文档</a>的介绍，本站未运行验证。</p>

<p lang="en">The project provides a command-line tool, a Swift package and a server compatible with OpenAI, Anthropic and Ollama interfaces. It handles text only, with no image, audio or embedding support. The NVIDIA model card cited by the README lists English as the supported language, so Chinese output needs particular care. This account is based on the <a href="https://github.com/maralski/dory2-metal">project documentation</a>; we have not run it.</p>
