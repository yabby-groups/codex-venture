---
category: "video"
summaryEn: "The preprint reports that an extra forward pass per chunk helps streaming video models follow a new prompt while largely preserving visual quality."
summaryZh: "预印本报告，每段增加一次前向计算，就能让流式视频模型更好地跟随新提示词，并大体保持画面质量。"
tags: ["streaming-video", "prompt-switching", "research"]
titleEn: "Why streaming AI video can keep following the old prompt"
titleZh: "为什么提示词换了，AI 视频还在演上一幕？"
editorial: {"score": 81, "tier": "standard", "audience": "core"}
published: "2026-11-29T02:31:18+08:00"
sources: [{"title": "Residual Guidance for Real-Time Interactive Video Generation", "url": "https://arxiv.org/abs/2611.32820"}]
---
<p lang="zh-CN">流式视频生成到一半时，即使缓存里只留着上一段画面，模型也可能在换提示词后继续照旧生成。Residual Guidance 预印本的作者报告，直接丢掉这些上下文又会损害画面连贯性。他们保留缓存，并在下一段画面开始去噪时加入一项校正，让新提示词更早影响画面。</p>

<p lang="en">A streaming video model can keep following the old prompt even when its cache holds only the previous chunk. The authors of the Residual Guidance preprint report that dropping the context disrupts visual continuity. Their method keeps the cache and applies a correction early in denoising the next chunk, when the new prompt can have more influence on what appears.</p>

<p lang="zh-CN">校正来自一次额外的模型计算。作者给上一段重新加噪，在不使用缓存的情况下按新提示词去噪一次，再把得到的残差用于下一段的早期去噪。作者报告，在单次和多次切换的实验中，模型都更能跟上新提示词，画面质量大体得以保持。方法无需重新训练，每段多一次前向计算。摘要没有给出额外计算对应的实际延迟。</p>

<p lang="en">The correction takes one extra forward pass per chunk. The method adds noise back to the previous chunk, denoises it once under the new prompt without using the cache, then applies the resulting residual early in denoising the next chunk. The authors report better prompt switching in both single- and multiple-switch tests, with visual quality largely preserved. The method requires no retraining, and the abstract does not quantify the added latency.</p>

<p lang="zh-CN">看样片时，可以记下换词后几帧才出现预期的主体、动作或场景变化，再检查切换处本应延续的细节，例如角色身份或运动方向，有没有突然跳变。</p>

<p lang="en">When reviewing a sample, count the frames from the prompt switch to the intended change in subject, action, or setting. Then look for abrupt changes in details meant to carry through the switch, such as a character’s identity or direction of motion.</p>
