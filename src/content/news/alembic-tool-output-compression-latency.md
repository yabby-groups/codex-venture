---
category: "models"
summaryEn: "A local tool-output compressor trades context savings for latency and needs a fallback when it invents path prefixes."
summaryZh: "本地压缩工具输出能节省上下文，但需要为延迟和模型编造路径准备兜底。"
tags: ["local-models", "agents", "tool-output"]
titleEn: "A local tool-output compressor that can take 35 seconds"
titleZh: "本地压缩工具输出，可能要多等 35 秒"
editorial: {"score": 74, "tier": "standard", "audience": "core"}
published: "2026-12-30T04:00:53+08:00"
sources: [{"title": "marinarosa/alembic-1.1-GGUF", "url": "https://huggingface.co/marinarosa/alembic-1.1-GGUF"}]
---
<p lang="zh-CN">压缩 Agent 的工具输出可以节省上下文，但在笔记本 CPU 上也可能让一次调用多等几十秒。<a href="https://huggingface.co/marinarosa/alembic-1.1-GGUF">Alembic 1.1 GGUF 官方模型卡</a>建议，只对至少 4,000 个字符的冗长输出调用，并设置超时后直接放行原文。</p>

<p lang="en">Compressing an agent’s tool output can save context, but a local call may add tens of seconds on a laptop CPU. The <a href="https://huggingface.co/marinarosa/alembic-1.1-GGUF">Alembic 1.1 GGUF model card</a> recommends reserving it for verbose outputs of at least 4,000 characters and passing the original output through if the call times out.</p>

<p lang="zh-CN">作者报告，在 6 个笔记本 CPU 线程上，处理约 1,500 至 2,600 个输入 token 并生成约 224 个 token 需要 16 至 35 秒。模型卡称，剩余的虚构内容主要是给相对路径加上原文没有的绝对路径前缀；对需要保真的输出字符串进行子串核验，并在失败时重试，可以降低这类错误。相关结果来自 240 条样本、单个训练种子的一次测试，不能代表跨种子的稳定表现。</p>

<p lang="en">The author reports 16–35 seconds on six laptop CPU threads for roughly 1,500–2,600 input tokens and 224 generated tokens. The model card says remaining fabrications mostly add absolute path prefixes absent from the source; checking that output strings requiring fidelity occur as substrings in the original, then retrying on failure, can reduce those errors. The results come from one 240-row test with a single training seed and do not establish stability across seeds.</p>
