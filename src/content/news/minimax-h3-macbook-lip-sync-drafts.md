---
category: "video"
summaryEn: "On a 24 GB M4 Pro MacBook Pro, the author produced a three-second 832×480 MiniMax H3 clip with sound. Use the sample to judge lip sync and check whether the clip meets your delivery spec."
summaryZh: "作者用 24 GB M4 Pro MacBook Pro 生成了约三秒、832×480 的 MiniMax H3 有声样片。先看片判断口型，再核对片长和分辨率是否满足交付要求。"
tags: ["minimax-h3", "apple-silicon", "local-video"]
titleEn: "Is a three-second MiniMax H3 clip enough for a lip-sync draft?"
titleZh: "MiniMax H3 在 MacBook 上生成的三秒样片，够做口型草稿吗？"
type: "comparisons"
version: "MiniMax H3 33B 4-bit GGUF with pi-H3 on a 24 GB M4 Pro, author test dated November 29, 2026"
verified: "2026-12-01"
status: "current"
tested: false
editorial: {"score": 76, "tier": "standard", "audience": "core"}
published: "2026-12-01T12:04:32+08:00"
sources: [{"title": "Gemini Omni 1.2 Quality... Locally on a MacBook? MiniMax H3 Blind Test ($0 vs $0.56)", "url": "https://dev.to/akartit/gemini-omni-12-quality-locally-on-a-macbook-minimax-h3-blind-test-0-vs-056-4le1"}]
---
<p lang="zh-CN">先看三秒咖啡馆人像的口型，再决定要不要下载 33B 模型。akartit 报告，2026 年 11 月 29 日，他在配备 24 GB 统一内存的 M4 Pro MacBook Pro 上，用 MiniMax H3 33B 的 4 位 GGUF 配合 pi-H3，生成了 3.04 秒、832×480 的有声视频。该配置通过 stable-diffusion.cpp 的 Metal 后端从 SSD 流式加载，作者记录的峰值内存为 7.55–7.57 GB。<a href="https://dev.to/akartit/gemini-omni-12-quality-locally-on-a-macbook-minimax-h3-blind-test-0-vs-056-4le1">作者的测试与样片入口</a></p>

<p lang="en">Watch three seconds of the talking café portrait before downloading a 33B model. Akartit reports that on November 29, 2026, a MacBook Pro with an M4 Pro and 24 GB of unified memory produced a 3.04-second, 832×480 clip with sound using a 4-bit GGUF of MiniMax H3 33B with pi-H3. The setup streamed from the SSD through the Metal backend in stable-diffusion.cpp, with reported peak memory use of 7.55–7.57 GB. <a href="https://dev.to/akartit/gemini-omni-12-quality-locally-on-a-macbook-minimax-h3-blind-test-0-vs-056-4le1">Author’s test and clips</a></p>

<p lang="zh-CN">判断草稿够不够用时，跟着一句台词看嘴部开合和声音是否对得上，再按交付要求核对片长和分辨率。作者的盲评里，这段人像与 Gemini Omni 1.2 Flash 样片同得 6/10，云端输出约 8 秒、720p。如果需要一次交付 8 秒的 720p 镜头，记录中的 MiniMax 样片在两项规格上都还差一截。</p>

<p lang="en">For a rough cut, follow one line of dialogue and check whether the mouth movements line up with the sound. Then check the clip length and resolution against your delivery spec. In the author’s blind comparison, the café portrait and the Gemini Omni 1.2 Flash clip both scored 6/10. The cloud clip ran for about eight seconds at 720p. If you need an eight-second 720p shot, the reported MiniMax clip falls short on both counts.</p>

<p lang="zh-CN">决定下载前还要看 SSD 余量。作者称 OpenLocalVideos 会在剩余空间低于 10 GB 时中止，这是工具的保护阈值。还需另查模型文件和缓存占用。本文依据作者记录，所给资料没有列出这段 MiniMax 样片的生成耗时。</p>

<p lang="en">Check free SSD space before downloading. The author says OpenLocalVideos stops when free space drops below 10 GB. That is the tool’s cutoff. Check the space needed for model files and caches separately. This comparison draws on the author’s report, and the available record gives no generation time for the MiniMax clip.</p>
