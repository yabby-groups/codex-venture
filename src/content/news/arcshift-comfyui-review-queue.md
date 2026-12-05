---
category: "open-source"
summaryEn: "This Windows frontend connects to local ComfyUI, lets you compare edits before saving, and turns a chosen image into a video’s opening frame. Every video still needs a manual review."
summaryZh: "Arcshift 连接 Windows 本机的 ComfyUI，支持保存前对比修改效果，并把选中的图用作视频首帧。视频任务始终需要人工审核。"
tags: ["comfyui", "windows", "image-to-video"]
titleEn: "Arcshift lets you pick a video’s first frame from your ComfyUI results"
titleZh: "用 Arcshift 从 ComfyUI 出图里挑一张做视频首帧"
type: "open-source"
version: "Windows frontend for local ComfyUI, README scope verified 2026-12-05"
verified: "2026-12-05"
status: "current"
tested: false
project: "dce97351f67390bdd2996cdc7c8c7be7ba342cf7de03c41444bfee966b24b09b"
editorial: {"score": 72, "tier": "standard", "audience": "core"}
published: "2026-12-05T22:00:32+08:00"
sources: [{"title": "xry1ch/Arcshift", "url": "https://github.com/xry1ch/Arcshift"}]
---
<p lang="zh-CN">用 Windows 本机的 ComfyUI 出一批图时，Arcshift 可以把挑图和选视频首帧接在同一个工作流程里。这个浏览器前端连接本机的 ComfyUI。按项目 README 描述，生成的图可以直接送进编辑器，也可以用作视频的第一帧。任务进入共享队列，结果审核后可保存或丢弃。</p>

<p lang="en">If you generate a batch of images in ComfyUI on Windows, Arcshift lets you pick an image and use it as the opening frame of a video in the same workflow. The browser frontend connects to a local ComfyUI installation. According to the project README, you can send a generated image straight to the editor or use it as the first frame of a video. Jobs share a queue where you can review results before saving or discarding them.</p>

<p lang="zh-CN">如果首帧还要修，图像编辑和图像后处理都提供 Compare，可在保存前对照改动。图片任务可以开启自动通过，视频任务则始终需要人工审核。打算批量做图生视频时，记得给成片逐条留出审核时间。本文依据项目文档，未运行验证。<a href="https://github.com/xry1ch/Arcshift">Arcshift 项目仓库</a></p>

<p lang="en">If the opening frame needs work, both image editing and image post-processing offer a Compare control so you can see what changed before saving. Image jobs can opt into automatic approval. Every video job requires manual review, so budget time to check each result when planning a batch. This write-up is based on the project documentation. We did not run the software. <a href="https://github.com/xry1ch/Arcshift">Arcshift repository</a></p>
