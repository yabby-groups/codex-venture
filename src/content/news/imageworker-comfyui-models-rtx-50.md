---
category: "image"
summaryEn: "The Windows app documents how it scans an existing ComfyUI model folder, with a current build aimed at RTX 50 hardware and CUDA 13."
summaryZh: "这个 Windows 工具可扫描现有 ComfyUI 模型目录；当前构建面向 RTX 50，并依赖 CUDA 13。"
tags: ["image-generation", "windows", "open-source"]
titleEn: "ImageWorker scans ComfyUI models on RTX 50 Windows PCs"
titleZh: "ImageWorker 可在 RTX 50 Windows 电脑上扫描现有 ComfyUI 模型"
editorial: {"score": 67, "tier": "standard", "audience": "core"}
published: "2026-12-25T04:00:16+08:00"
sources: [{"title": "kirinonakar/ImageWorker", "url": "https://github.com/kirinonakar/ImageWorker"}]
---
<p lang="zh-CN">已有 ComfyUI 模型的 RTX 50 用户，可以考虑让 <a href="https://github.com/kirinonakar/ImageWorker">ImageWorker</a> 直接扫描现有目录。项目 README 称，这个 Windows x64 图像和视频生成界面会递归查找模型文件，不会复制或修改它们。</p>

<p lang="en">RTX 50 users with an existing ComfyUI model collection can consider pointing <a href="https://github.com/kirinonakar/ImageWorker">ImageWorker</a> at that directory. The project README says the Windows x64 image and video generation app scans for model files recursively without copying or modifying them.</p>

<p lang="zh-CN">当前构建面向 RTX 50 系列，需要 CUDA 13 的 cuBLAS、cuBLASLt 和 MSVC 运行时。模型家族的识别依赖文件及文件夹名称，因此重命名可能改变显示结果或模型配对。项目使用 stable-diffusion.cpp 和 GGML CUDA 进行推理；这些功能和限制来自项目文档，本站未运行验证。</p>

<p lang="en">The current build targets the RTX 50 series and requires CUDA 13 cuBLAS and cuBLASLt libraries plus the MSVC runtime. It identifies model families from file and folder names, so renaming them can change what appears or how files are paired. The project uses stable-diffusion.cpp and GGML CUDA for inference; these capabilities and limits come from its documentation and have not been tested by us.</p>
