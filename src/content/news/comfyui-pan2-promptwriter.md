---
category: "open-source"
summaryEn: "A ComfyUI node uses a compatible local text encoder to turn a one-line shot idea into PAN2’s positive JSON and negative prompt. The example graph covers both text-to-video and image-to-video."
summaryZh: "这个 ComfyUI 节点用兼容的本地文本编码器，把一句镜头构想改写成 PAN2 所需的正向 JSON 和负向提示词。示例工作流覆盖文生视频和图生视频。"
tags: ["comfyui", "pan2", "video-generation"]
titleEn: "A ComfyUI node turns a one-line shot idea into PAN2 prompts locally"
titleZh: "这个 ComfyUI 节点能在本地把一句分镜改成 PAN2 提示词"
type: "open-source"
version: "README requirements for ComfyUI 0.45+"
verified: "2026-11-30"
status: "current"
tested: false
project: "e0e5a74972aa7d5c89816b558e62265ecd13ef26bd9c4242871049e518b0a20c"
editorial: {"score": 71, "tier": "standard", "audience": "core"}
published: "2026-11-30T07:33:04+08:00"
sources: [{"title": "benjiyaya/ComfyUI-PAN2-PromptWriter", "url": "https://github.com/benjiyaya/ComfyUI-PAN2-PromptWriter"}]
---
<p lang="zh-CN">把一句镜头草稿交给 PAN2 PromptWriter，节点会在视频生成前输出一对提示词。按维护者 benjiyaya 的 README，节点通过 ComfyUI 原生的 Generate Text 路径运行随附的 PAN2 改写策略，把草稿整理成结构化的正向 JSON 和考虑片段时长的负向提示词。提交渲染前，可以先读一遍正向提示词里的运镜和事件安排，再检查负向提示词。</p>

<p lang="en">Give PAN2 PromptWriter a one-line shot description and the node returns a pair of prompts before video generation. According to maintainer benjiyaya’s README, it runs the bundled PAN2 rewriting policy through ComfyUI’s native Generate Text path, turning the draft into a structured positive JSON prompt and a negative prompt that accounts for clip duration. Before rendering, you can review the camera moves and timing of events in the positive prompt, then check the negative prompt.</p>

<p lang="zh-CN">如果工作流已经用 CLIP Loader 的 <code>pan2</code> 类型加载了 Qwen3.5-9B，README 将它列为可复用的改写器。换用其他兼容 Generate Text 的指令模型时，图生视频的改写仍需要视觉能力。项目文档要求 ComfyUI 0.45+，并提供一个可在文生视频和图生视频之间切换的示例工作流。本文依据项目文档，节点的运行表现和必填字段校验尚未实测。<a href="https://github.com/benjiyaya/ComfyUI-PAN2-PromptWriter">项目与示例工作流</a></p>

<p lang="en">If your workflow already loads Qwen3.5-9B with the <code>pan2</code> CLIP Loader type, the README lists it as a rewriter you can reuse. If you switch to another instruction model compatible with Generate Text, image-to-video rewriting still requires vision support. The docs specify ComfyUI 0.45+ and include an example workflow that switches between text-to-video and image-to-video. This write-up is based on the project docs. Runtime behavior and required-field validation remain untested. <a href="https://github.com/benjiyaya/ComfyUI-PAN2-PromptWriter">Project and example workflow</a></p>
