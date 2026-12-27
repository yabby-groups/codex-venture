---
category: "coding"
summaryEn: "A Buddy author describes keeping model experts in storage to run a 31 GB model on a 16 GB Android phone, with quantization, speed and heat tradeoffs."
summaryZh: "Buddy 作者介绍了如何将专家层留在存储中，让 16 GB 内存的安卓手机运行 31 GB 模型，以及量化、速度和散热的代价。"
tags: ["android", "local-ai", "mixture-of-experts"]
titleEn: "A 16 GB Android phone runs a 31 GB model by reading experts from storage"
titleZh: "16 GB 安卓手机运行 31 GB 模型：专家层按需从存储读取"
type: "comparisons"
version: "作者于 2026-12-27 描述的 Buddy Engine 方案"
verified: "2026-12-28"
status: "current"
tested: false
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2026-12-28T04:06:13+08:00"
sources: [{"title": "How I fit a 31 GB model on my Android phone for an offline AI agent", "url": "https://dev.to/ghorbelhamdi/how-i-fit-a-31-gb-model-on-my-android-phone-for-an-offline-ai-agent-2gn8"}]
---
<p lang="zh-CN">模型文件有 31 GB，并不意味着运行时必须把它们全部装进手机内存。Buddy 的作者 ghorbelhamdi 描述了一种离线运行方案：在 16 GB 内存的安卓手机上，把模型的稠密层放到 GPU，专家层则按需从存储读取。这是作者报告的案例，尚无本批材料中的独立测试支持。</p>

<p lang="en">A 31 GB model file does not necessarily have to fit entirely in a phone’s memory at runtime. Buddy author ghorbelhamdi describes an offline approach for an Android phone with 16 GB of memory: dense layers run on the GPU, while expert layers are read from storage as needed. This is the author’s account; the supplied material does not include independent testing.</p>

<p lang="zh-CN">作者使用的 Qwen4-35B-A3B 是混合专家模型：每层有多个专家，每个生成的 token 只使用其中一部分。Buddy Engine 将专家量化到 2 位，并缓存常用专家；量化降低了存储需求，但这也不是完整精度的模型。作者称，在骁龙 8 Gen 3 手机上、从冷机开始运行时，内存占用约为 6–7 GB，生成速度约为每秒 9–13 个 token，具体取决于文本。</p>

<p lang="en">The author’s Qwen4-35B-A3B is a mixture-of-experts model: each layer contains multiple experts, and only some are used for each generated token. Buddy Engine quantizes the experts to two bits and caches frequently used ones, reducing storage requirements at the expense of full precision. The author reports roughly 6–7 GB of memory use on a Snapdragon 8 Gen 3 phone starting cool, with generation at about 9–13 tokens per second depending on the text.</p>

<p lang="zh-CN">代价还包括存储读取和散热。作者称，引擎会监测温度，必要时减速或暂停；其离线代理完成一个小型安卓应用的构建与安装约需五分钟。速度、内存占用和完成效果都是作者自报，不能直接推广到其他手机或持续运行场景。想了解实现思路，可阅读<a href="https://dev.to/ghorbelhamdi/how-i-fit-a-31-gb-model-on-my-android-phone-for-an-offline-ai-agent-2gn8">作者的原文</a>。</p>

<p lang="en">Storage reads and heat are part of the tradeoff. The author says the engine monitors temperature and slows down or pauses when necessary, and that the offline agent took about five minutes to build and install a small Android app. Those speed, memory and task results are self-reported and should not be assumed for other phones or sustained runs. The <a href="https://dev.to/ghorbelhamdi/how-i-fit-a-31-gb-model-on-my-android-phone-for-an-offline-ai-agent-2gn8">author’s account</a> describes the design.</p>
