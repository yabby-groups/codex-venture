---
category: "video"
summaryEn: "A preprint reports a 4.3-point video QA gain with a 0.8B interpreter and a 9B compiler. Whether reuse pays off locally depends on the compilation cost and the number of questions per clip."
summaryZh: "预印本报告，0.8B 解读模型搭配 9B 编译器，视频问答比完整上下文基线高 4.3 分。本地部署是否划算，还要看编译开销和每段视频会被问几次。"
tags: ["video-qa", "lora", "vision-language-models"]
titleEn: "Video-as-Weights turns one clip into a reusable LoRA"
titleZh: "Video-as-Weights 把一段视频编译成可反复问答的 LoRA"
editorial: {"score": 81, "tier": "standard", "audience": "core"}
published: "2026-11-29T23:01:58+08:00"
sources: [{"title": "Video-as-Weights: Compiling a Video Once into Parametric and Token Memory", "url": "https://arxiv.org/abs/2611.28221"}]
---
<p lang="zh-CN">Video-as-Weights 可以在收到第一个问题之前就处理视频。编译模型看完视频后，为参数冻结的解读模型生成一份视频专用的 LoRA 权重，还可以生成前缀 token。同一段视频的后续问题可以复用这份产物。</p>

<p lang="en">Video-as-Weights can process a video before the first question arrives. A compiler model watches the clip and generates video-specific LoRA weights for a frozen interpreter, optionally adding prefix tokens. Later questions about the same clip can reuse that representation.</p>

<p lang="zh-CN">作者在六个视频问答基准上报告，使用 9B 编译器时，0.8B 解读模型比完整读取视频上下文的基线高 4.3 分。原上下文最多包含 8,192 个视觉 token，编译后的表示用生成权重搭配 64 个前缀 token。摘要里的内存比较以原视频的 KV 缓存为参照。评估本地部署时，可以分别记录首次编译成本、每段视频的产物体积，以及后续每次问答的显存占用，再按实际提问次数算账。<a href="https://arxiv.org/abs/2611.28221">arXiv 预印本</a></p>

<p lang="en">Across six video QA benchmarks, the authors report that a 0.8B interpreter paired with a 9B compiler scored 4.3 points above the full-context baseline. The original context used up to 8,192 visual tokens, while the compiled representation combined generated weights with 64 prefix tokens. The abstract uses the original video’s KV cache as its memory baseline. To evaluate a local deployment, track the upfront compilation cost, the stored size per clip, and the GPU memory needed per question, then factor in how often each clip gets queried. <a href="https://arxiv.org/abs/2611.28221">arXiv preprint</a></p>
