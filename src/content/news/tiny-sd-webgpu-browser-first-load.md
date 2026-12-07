---
category: "models"
summaryEn: "The quantized Tiny SD package targets browser-based text-to-image generation via ONNX Runtime Web. An empty-cache run can show how much data a prototype actually downloads before producing its first image."
summaryZh: "这套量化版 Tiny SD 面向浏览器文生图，模型卡提供了 ONNX Runtime Web 接入片段。做网页原型时，可以用空缓存测一遍首访，看看生成第一张图前实际要下载多少数据。"
tags: ["tiny-sd", "webgpu", "onnx-runtime-web", "text-to-image"]
titleEn: "Vikas Ghodke releases a Tiny SD package for browser WebGPU"
titleZh: "Vikas Ghodke 发布面向浏览器 WebGPU 的 Tiny SD 模型包"
editorial: {"score": 66, "tier": "standard", "audience": "core"}
published: "2026-12-08T04:00:33+08:00"
sources: [{"title": "vikasghodke/tiny-sd-webgpu-500mb", "url": "https://huggingface.co/vikasghodke/tiny-sd-webgpu-500mb"}]
---
<p lang="zh-CN">Vikas Ghodke 在 Hugging Face 发布了面向浏览器 WebGPU 的 Tiny SD 文生图模型包。项目名里的「500 MB」是标称值，用户首访实际要下载多少数据还有待实测。模型卡给出了用 ONNX Runtime Web 接入仓库模型的代码片段。Ghodke 负责量化、ONNX 封装和 WebGPU 流程，底模来自 Segmind，生成结果由 Ollin Boer Bohan 的轻量解码器 TAESD 转成图像。 <a href="https://huggingface.co/vikasghodke/tiny-sd-webgpu-500mb">Hugging Face 模型卡</a></p>

<p lang="en">Vikas Ghodke published a Tiny SD text-to-image package for browser WebGPU on Hugging Face. The 500 MB figure comes from the project name, and the actual first-visit transfer size still needs to be measured. The model card shows how to point ONNX Runtime Web at the repository. Ghodke handled quantization, ONNX packaging, and the WebGPU pipeline. The package uses Segmind’s Tiny SD weights and Ollin Boer Bohan’s TAESD, a lightweight decoder that turns the model’s output into an image. <a href="https://huggingface.co/vikasghodke/tiny-sd-webgpu-500mb">Hugging Face model card</a></p>

<p lang="zh-CN">如果要把它接进网页原型，先用目标设备和浏览器确认 WebGPU 可用，再在空缓存下生成第一张图，用开发者工具的 Network（网络）面板查看实际请求了哪些模型文件、传输了多少数据。设备兼容性和生成耗时仍待实测。模型卡列出的许可是 CreativeML Open RAIL-M，接入前可核对条款是否适合预期用途。</p>

<p lang="en">For a web prototype, check WebGPU on the browsers and devices you intend to support. Then generate a first image with an empty cache and use the browser’s Network panel to see which model files are fetched and how many bytes are transferred. Device compatibility and generation time still need testing. The card lists the CreativeML Open RAIL-M license, so check its terms against your intended use.</p>
