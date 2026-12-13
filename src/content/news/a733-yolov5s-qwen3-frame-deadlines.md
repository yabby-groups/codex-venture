---
category: "models"
summaryEn: "Use the reported frame misses and LLM decode speed from a shared-board benchmark to plan an end-to-end camera test."
summaryZh: "视觉检测和 4B 模型同板运行时，交付帧率和帧超时率回答的是两个问题。这组作者自测数据可用来设计下一轮真实摄像头测试。"
tags: ["edge-ai", "yolov5s", "qwen3", "benchmarking"]
titleEn: "YOLOv5s reached 30 FPS alongside Qwen3 4B and missed 1.73% of frame deadlines"
titleZh: "YOLOv5s 和 Qwen3 4B 同板运行，30 FPS 下仍有 1.73% 的帧超时"
blocks: [{"kind": "notice", "text": {"en": "For the camera trial, log scheduled arrival and detection completion for each frame while the model is decoding. Report delivered FPS, the share of scheduled frames that finish late or are skipped, and decode tokens per second over the same window.", "zh": "用真实摄像头复测时，在模型解码期间记录每帧的计划到达时间和检测完成时间。在同一计时窗口内报告交付帧率、迟到或跳过的帧占计划帧数的比例，以及每秒解码 token 数。"}, "title": {"en": "What to log in a camera trial", "zh": "真实摄像头复测要记什么"}}]
type: "workflows"
version: "Allwinner A733, V35 YOLOv5s, Qwen3 4B Thinking 2507 Q4_K_M"
verified: "2026-12-14"
status: "current"
tested: false
editorial: {"score": 79, "tier": "standard", "audience": "core"}
published: "2026-12-14T04:02:41+08:00"
sources: [{"title": "YOLOv5s at 30 FPS next to Qwen3 4B on one Allwinner A733 board", "url": "https://dev.to/jeremsix/yolov5s-at-30-fps-next-to-qwen3-4b-on-one-allwinner-a733-board-4e2n"}]
---
<p lang="zh-CN">视觉检测跑到了 30.00 FPS，仍有 332 帧没赶上期限。TrapLab 开发者 jerem-six 报告，他在一块 Allwinner A733 板上同时用 NPU 跑 YOLOv5s、用 CPU 跑 Qwen3 4B。在 639.81 秒的运行中，19,194 个帧期限错过了 332 个，占 1.73%，语言模型同期解码速度为 2.235 token/s。<a href="https://dev.to/jeremsix/yolov5s-at-30-fps-next-to-qwen3-4b-on-one-allwinner-a733-board-4e2n">jerem-six 的自测记录</a></p>

<p lang="en">Object detection ran at 30.00 FPS and still missed 332 frame deadlines. TrapLab developer jerem-six reports running YOLOv5s on the NPU and Qwen3 4B on the CPU of a single Allwinner A733 board. Over 639.81 seconds, vision missed 332 of 19,194 deadlines, or 1.73%, while the language model decoded at 2.235 tokens per second. <a href="https://dev.to/jeremsix/yolov5s-at-30-fps-next-to-qwen3-4b-on-one-allwinner-a733-board-4e2n">jerem-six’s benchmark report</a></p>

<p lang="zh-CN">作者的计时规则是从计划到达起算，检测超过一个帧周期（33.33 毫秒）就算迟到，积压时跳过的帧也计入超时。视觉端循环使用 88 张预处理好的 640 × 640 RGB 图像，语言端运行 Q4_K_M 量化的 Qwen3 4B Thinking 2507。这个结果能给同板原型提供一个起点。选板前，把真实摄像头的采集和预处理纳入计时窗口，再按应用能接受的超时率和解码速度验收。</p>

<p lang="en">The author marked a frame late if detection finished more than one frame period, 33.33 ms, after scheduled arrival. Frames skipped when the workload backed up also counted as misses. Vision reused 88 prepared 640 × 640 RGB frames, and the language workload used Qwen3 4B Thinking 2507 in Q4_K_M quantization. Use the result as a starting point for a shared-board prototype. Before choosing the board, include real camera capture and preprocessing in the timing window and judge the run against the miss rate and decode speed your application can tolerate.</p>
