---
category: "agents"
summaryEn: "Ollama can now run Ai2’s MolmoWeb2 browser agent models locally, but using them with a browser also requires a Chrome extension."
summaryZh: "Ollama 已支持在本地运行 Ai2 的 MolmoWeb2 浏览器 Agent，但浏览器操作还需要配合 Chrome 扩展。"
tags: ["ollama", "molmoweb2", "browser-agents"]
titleEn: "Ollama adds MolmoWeb2, with a Chrome extension required"
titleZh: "Ollama 支持 MolmoWeb2：操作网页还需 Chrome 扩展"
editorial: {"score": 62, "tier": "standard", "audience": "core"}
published: "2026-12-20T22:01:02+08:00"
sources: [{"title": "v0.40.24", "url": "https://github.com/ollama/ollama/releases/tag/v0.40.24"}]
---
<p lang="zh-CN">Ollama 0.40.24 开始支持在本地运行 Ai2 的 MolmoWeb2：这组浏览器 Agent 模型通过读取网页截图执行任务，提供 2B、4B、9B 和 27B 四种尺寸。想尝试的用户还需要安装 Ai2 的 Chrome 扩展；仅拉取模型并不能完成浏览器端配置。</p>

<p lang="en">Ollama 0.40.24 adds local support for Ai2’s MolmoWeb2, a family of browser agent models that work on website tasks by reading screenshots. The models come in 2B, 4B, 9B, and 27B sizes. Trying them also requires Ai2’s Chrome extension; pulling a model alone does not complete the browser setup.</p>

<p lang="zh-CN">Ollama 的<a href="https://github.com/ollama/ollama/releases/tag/v0.40.24">发布记录</a>给出了拉取 9B 版本的命令，并将扩展的设置步骤指向模型页面。该记录没有提供任务成功率或硬件需求，因此选择模型尺寸时还需要查看具体配置。</p>

<p lang="en">The <a href="https://github.com/ollama/ollama/releases/tag/v0.40.24">release notes</a> include a command to pull the 9B model and point to the model page for extension setup. They do not specify task success rates or hardware requirements, so those remain considerations when choosing a model size.</p>
