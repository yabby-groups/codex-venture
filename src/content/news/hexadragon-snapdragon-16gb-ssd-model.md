---
category: "models"
summaryEn: "HexaDragon’s proposed way to fit a 35B model on a 16GB Snapdragon laptop relies on SSD storage and a dedicated Linux engine, with compatibility and quality trade-offs."
summaryZh: "HexaDragon 将大表放在 SSD 上，试图让 35B 模型适配 16GB 骁龙笔记本；代价包括专用 Linux 引擎和作者报告的质量损失。"
tags: ["snapdragon-x", "local-models", "linux", "gguf"]
titleEn: "A 35B model on a 16GB Snapdragon laptop comes with an SSD and engine trade-off"
titleZh: "16GB 骁龙笔记本跑 35B 模型：用 SSD 换内存，还要专用引擎"
editorial: {"score": 79, "tier": "standard", "audience": "core"}
published: "2026-12-27T20:00:47+08:00"
sources: [{"title": "RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon", "url": "https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon"}]
---
<p lang="zh-CN">想在 16GB 内存的骁龙笔记本上运行较大的本地模型，HexaDragon 给出的方案是把一张 11.5GB 的 n-gram 表留在 SSD 上，让引擎按需读取。项目作者 RagingGirlAI 在<a href="https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon">官方模型卡</a>中称，下载总量为 22.4GB，运行时约需 10GB 内存，为系统和其他程序留下约 6GB。</p>

<p lang="en">HexaDragon’s approach to running a larger local model on a Snapdragon laptop with 16GB of memory is to keep an 11.5GB n-gram table on the SSD and read rows as needed. In the <a href="https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon">official model card</a>, project author RagingGirlAI says the download totals 22.4GB and the model needs about 10GB of RAM, leaving roughly 6GB for the system and other programs.</p>

<p lang="zh-CN">这个选择有明确的软件边界：模型卡称它面向 Snapdragon X 笔记本上的 Linux，只能使用随附的 HexaDragon-16GB 引擎，不能用 llama.cpp、LM Studio 或 Ollama 加载，也不支持 Windows。下载前应同时考虑 SSD 空间和这些兼容性限制。</p>

<p lang="en">The software constraints are specific: the model card targets Linux on Snapdragon X laptops and says the model works only with the included HexaDragon-16GB engine. It cannot be loaded by llama.cpp, LM Studio or Ollama, and Windows is unsupported. SSD capacity and software compatibility therefore matter before downloading.</p>

<p lang="zh-CN">当前提供的 RSI16-22 构建基于 WarCollarIndustries 的 Qwen4-35B-A3B-Chiseled。作者在 32 段未参与搜索的文本上报告，相比 8 位原模型的质量损失为 4.0%，中文差距最大；这些是项目自测结果，不能替代独立验证。模型卡还报告了速度，但给出的摘录不足以核对完整测试环境。</p>

<p lang="en">The downloadable RSI16-22 build is based on WarCollarIndustries’ Qwen4-35B-A3B-Chiseled. On 32 texts excluded from the search, the author reports a 4.0% quality loss against the 8-bit original, with the largest gap in Chinese. These are project-reported results, not independent verification. The card also reports speeds, though the available excerpt does not establish the full test environment.</p>
