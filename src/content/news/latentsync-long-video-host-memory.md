---
category: "video"
summaryEn: "A creator reports that splitting a long recording into 320-frame chunks completed a LatentSync run that had stopped near the Kaggle machine's host-memory limit."
summaryZh: "一位创作者报告，将长视频按 320 帧分块后，完成了此前因接近 Kaggle 主机内存上限而停止的 LatentSync 任务。"
tags: ["latentsync", "video", "memory"]
titleEn: "A Long LatentSync Video Hit Host RAM Before VRAM"
titleZh: "长视频跑 LatentSync：先碰到上限的是系统内存"
type: "comparisons"
version: "LatentSync 1.6, commit a229c39"
verified: "2026-12-21"
status: "current"
tested: false
editorial: {"score": 69, "tier": "standard", "audience": "core"}
published: "2026-12-21T04:05:37+08:00"
sources: [{"title": "LatentSync 1.6 on long videos: upstream hit 29.2 GiB host RAM on a free T4, 320-frame chunks finished it", "url": "https://dev.to/zero5works/latentsync-16-on-long-videos-upstream-hit-292-gib-host-ram-on-a-free-t4-320-frame-chunks-5ep"}]
---
<p lang="zh-CN">长视频口型同步失败时，值得检查系统内存，而不只是 GPU 显存。Zero5 Works 报告，在免费 Kaggle T4 上处理一段 67.7 秒、1080p、30 fps 的视频时，LatentSync 1.6 原版在回贴人脸阶段的主机内存达到 29.2 GiB，保护程序随即停止运行，没有输出视频。</p>

<p lang="en">When lip-sync generation fails on a long video, check system memory as well as GPU VRAM. Zero5 Works reported that, on a free Kaggle T4, upstream LatentSync 1.6 reached 29.2 GiB of host RAM while pasting faces back into a 67.7-second, 1080p, 30 fps recording. A memory guard stopped the run before it produced a video.</p>

<p lang="zh-CN">作者称，原版会在内存中保留视频帧、人脸裁剪和结果；将同一素材按 320 帧分块后，处理在 56.9 分钟完成，每块峰值为 10.4 GiB。两次运行使用 LatentSync 提交 a229c39、fp16 和同一块 T4 等设置。作者的质量测试使用另一段 20 秒素材，公开演示则使用 9.6 秒素材；这些结果不能直接当作长视频的质量验证。这里是对作者记录的资料分析，本站未运行该流程。</p>

<p lang="en">According to the author, upstream keeps frames, face crops and results in memory. Splitting the same recording into 320-frame chunks completed in 56.9 minutes, with a reported peak of 10.4 GiB per chunk. Both runs used LatentSync commit a229c39, fp16 and one T4 among their settings. The author's quality test used a separate 20-second clip, and the public demo used a 9.6-second clip; neither directly validates the long video's quality. This is an analysis of the author's account; we did not run the workflow.</p>
