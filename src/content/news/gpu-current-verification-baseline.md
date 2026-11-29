---
category: "models"
summaryEn: "Tom Kimpson’s preprint reports that GPU current can help detect training. An incomplete baseline can flood the monitor with alarms, while a contaminated one can make it miss training without an obvious warning."
summaryZh: "Tom Kimpson 的预印本用 GPU 供电电流识别训练活动。基线漏采可能导致大量误报，混入训练负载则可能造成难以察觉的漏报。"
tags: ["gpu", "compute-verification", "ai-governance"]
titleEn: "GPU current can reveal training if the baseline holds up"
titleZh: "用 GPU 电流识别训练，先看基线有没有采准"
type: "insights"
version: "arXiv:2611.29982 (submitted 2026-11-23)"
verified: "2026-11-29"
status: "current"
tested: false
editorial: {"score": 74, "tier": "standard", "audience": "vertical"}
published: "2026-11-29T20:02:09+08:00"
sources: [{"title": "Distinguishing AI training from inference via GPU auxiliary-cable current", "url": "https://arxiv.org/abs/2611.29982"}]
---
<p lang="zh-CN">在 Tom Kimpson 的 GPU 电流监测试验里，如果基线漏采空闲状态，监测器会在 99.97% 的已申报空闲时间里报警。如果基线混入训练负载，问题可能更难察觉。作者报告，监测器可能漏掉隐蔽训练，同时在已申报负载运行期间没有发出警报。<a href="https://arxiv.org/abs/2611.29982">arXiv 预印本，2026 年 11 月 23 日提交</a></p>

<p lang="en">In Tom Kimpson’s GPU current monitoring experiment, leaving idle operation out of the baseline made the monitor raise an alarm during 99.97% of declared idle time. Including training in the baseline could create a subtler problem. Kimpson reports that the monitor could miss hidden training while raising no alarms during declared work. <a href="https://arxiv.org/abs/2611.29982">arXiv preprint, submitted November 23, 2026</a></p>

<p lang="zh-CN">Kimpson 共记录了 23.4 小时的 GPU 供电电流，以空闲和推理电流作为允许负载的参照。在预印本报告的连续监测试验中，监测器检出了与已申报推理交替运行的全部 188 个训练时段，检出延迟的中位数为 3.0 秒。这些数字只适用于论文报告的实验条件。</p>

<p lang="en">Kimpson recorded 23.4 hours of GPU supply current and used idle and inference readings as the reference for permitted workloads. In the continuous monitoring test reported in the preprint, the monitor detected all 188 training episodes interleaved with declared inference, with a median detection delay of 3.0 seconds. Those figures apply to the experimental conditions reported in the paper.</p>

<p lang="zh-CN">评审这类算力核验方案时，可以追问基线覆盖了哪些允许的运行状态，以及采集时由谁独立核对实际运行的负载。第一项关系到正常运行会不会频繁触发警报。第二项关系到监测器据以判断异常的参照是否可信。</p>

<p lang="en">When reviewing a compute verification proposal like this, ask which permitted operating states the baseline covers and who independently checks what workloads are running during collection. The first affects how often normal operation triggers alarms. The second affects whether the monitor has a trustworthy reference for spotting anomalies.</p>
