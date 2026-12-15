---
category: "image"
summaryEn: "Two new nodes bring seamless texture generation to supported ComfyUI model families, including Flux and Qwen Image."
summaryZh: "两个新节点为 Flux、Qwen Image 等受支持的 ComfyUI 模型提供无缝纹理生成功能。"
tags: ["comfyui"]
titleEn: "ComfyUI adds seamless tiling nodes for image models"
titleZh: "ComfyUI 新增无缝平铺节点，可用多种图像模型制作纹理"
editorial: {"score": 59, "tier": "standard", "audience": "core"}
published: "2026-12-15T10:01:01+08:00"
sources: [{"title": "v0.49.0", "url": "https://github.com/Comfy-Org/ComfyUI/releases/tag/v0.49.0"}]
---
<p lang="zh-CN">ComfyUI v0.49.0 新增两个无缝平铺节点，让使用受支持图像模型的创作者可以尝试生成边缘衔接的纹理，用于游戏素材、网页背景或材质。发布说明将节点列为“Seemless Tiling”和“Seemless Tiling (VAE)”；后者针对变分自编码器（VAE），即工作流中负责图像编码与解码的组件。</p>

<p lang="en">ComfyUI v0.49.0 adds two seamless tiling nodes for creators who want to try generating edge-matching textures for game assets, web backgrounds or materials. The release notes list them as “Seemless Tiling” and “Seemless Tiling (VAE)”; the latter targets the variational autoencoder, the workflow component that encodes and decodes images.</p>

<p lang="zh-CN">官方列出的支持模型家族包括 Flux、Ideogram、Krea、MOSS、Qwen Image、Z image 和 Minimax Image。发布说明没有给出这两个节点的接线步骤或各模型的效果对比，因此使用时仍需检查生成纹理的拼接效果。</p>

<p lang="en">The release lists Flux, Ideogram, Krea, MOSS, Qwen Image, Z image and Minimax Image among the supported model families. It does not specify how to wire the two nodes or compare results across models, so creators will still need to inspect how their generated textures join.</p>
