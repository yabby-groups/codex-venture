---
category: "open-source"
summaryEn: "Cloudflare’s TEPD design separates tokenization and vision encoding from prefill and decode after CPU contention and GPU memory pressure exposed limits in standard PD disaggregation."
summaryZh: "Cloudflare 将 tokenizer 和视觉编码器从 prefill、decode 中独立出来，以应对 CPU 争用、GPU 显存压力和多模态大输入的 OOM 风险。"
tags: ["multimodal", "inference", "serving", "cloudflare", "disaggregation"]
titleEn: "Cloudflare’s TEPD design moves multimodal preprocessing out of the model path"
titleZh: "Cloudflare 用 TEPD 拆开多模态推理的输入处理瓶颈"
blocks: [{"kind": "notice", "text": {"en": "Cloudflare's report covers an architecture proposal and benchmark on its DeepSeek-V4.1-Flash-1214 deployment; the source excerpt does not provide quantitative benchmark results.", "zh": "Cloudflare 的文章记录了其在 DeepSeek-V4.1-Flash-1214 部署上的架构实践与测试，但给定摘录未提供具体基准数字。"}, "title": {"en": "Evidence boundary", "zh": "证据边界"}}]
editorial: {"score": 76, "tier": "standard", "audience": "vertical"}
published: "2026-12-24T14:00:45+08:00"
sources: [{"title": "Beyond prefill-decode: scaling open-weight multimodal LLMs with TEPD disaggregation", "url": "https://blog.cloudflare.com/tepd-disaggregation"}]
---
<h2><span lang="zh-CN">多模态推理的首 token 瓶颈，可能发生在模型之前</span><span lang="en">The first-token bottleneck may sit before the model</span></h2>

<p lang="zh-CN">Cloudflare 在 2026 年 12 月 23 日发布的部署记录显示，标准的 prefill-decode（PD）拆分并不能覆盖多模态请求的全部成本。在 Workers AI 为 DeepSeek-V4.1-Flash-1214 提供服务时，团队把输入处理拆成 tokenize、encode、prefill、decode 四个可独立扩容的阶段，称为 TEPD。这里的 tokenize 是把请求转成 token，encode 则处理图像等多模态输入。</p>

<p lang="en">A December 23, 2026 deployment report from Cloudflare shows why prefill-decode (PD) disaggregation does not cover every cost in multimodal serving. For its Workers AI deployment of DeepSeek-V4.1-Flash-1214, the team separated the request path into four independently scalable stages—tokenize, encode, prefill, and decode—calling the design TEPD. Tokenize converts the request into tokens, while encode handles multimodal inputs such as images.</p>

<h2><span lang="zh-CN">为什么要把两个阶段移出 GPU</span><span lang="en">Why move two stages out of the GPU path</span></h2>

<p lang="zh-CN">Cloudflare 给出的第一个问题是 tokenization 竞争 CPU 资源。大请求集中到来时，tokenizer 会延长 time to first token（TTFT），即用户等待模型吐出首个 token 的时间。第二个问题出现在视觉输入：视觉编码器与语言模型争用 GPU，既减少可用于 KV cache 的显存，也可能让大输入触发 out-of-memory。将 tokenizer 放在 CPU 服务中，并让视觉编码器独立部署，意味着这两类负载可以按各自的压力路由和扩容。</p>

<p lang="en">Cloudflare identifies two separate sources of contention. First, tokenization competes for CPU capacity; when large requests arrive together, it can increase time to first token (TTFT), the wait before the first generated token. Second, vision encoders compete with the language model for GPU resources, reducing memory available for the KV cache and potentially causing out-of-memory failures on large inputs. Running tokenizers as CPU services and separating vision encoding lets each workload be routed and scaled according to its own pressure.</p>

<h2><span lang="zh-CN">给平台工程师的判断顺序</span><span lang="en">A practical order of diagnosis</span></h2>

<ul><li><span lang="zh-CN">先测量 TTFT 是否随输入长度或 CPU 负载上升，再判断是否需要独立 tokenizer。</span><span lang="en">Measure whether TTFT rises with input size or CPU load before deciding to split tokenization.</span></li><li><span lang="zh-CN">对多模态请求观察视觉预处理的 GPU 显存和计算占用；大输入 OOM 指向 encode 与语言模型之间的资源争用。</span><span lang="en">Track GPU memory and compute used by vision preprocessing; OOMs on large inputs point to contention between encode and the language model.</span></li><li><span lang="zh-CN">只有在这些阶段的负载曲线明显不同于 prefill 或 decode 时，独立扩容才有明确价值。</span><span lang="en">Independent scaling is most defensible when these stages show load patterns that differ materially from prefill or decode.</span></li></ul>

<p lang="zh-CN">Cloudflare 表示会把这种架构应用到其服务中的所有模型，并先在该 DeepSeek 部署上实现和评估。给定记录没有公开具体吞吐、TTFT 或成本数字，因此它支持的是架构取舍和排障方向，而不是某个普遍的性能提升承诺。</p>

<p lang="en">Cloudflare says it plans to apply the architecture across the models on its service, starting with this DeepSeek deployment. The supplied record does not publish throughput, TTFT, or cost figures, so it supports an architectural and troubleshooting decision rather than a general promise of a particular performance gain.</p>
