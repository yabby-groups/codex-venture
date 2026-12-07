---
category: "open-source"
summaryEn: "The December 5 update adds Qwen4-35B-A3B and moves image reading to the CPU by default. The project has validated one 16 GB RDNA2 system."
summaryZh: "12 月 5 日的更新加入 Qwen4-35B-A3B，默认由 CPU 读取图像。项目目前只验证过一套配有 16 GB RDNA2 显卡的整机配置。"
tags: ["notensorstrata", "qwen4", "rdna2", "local-inference"]
titleEn: "NoTensorStrata adds Qwen4-35B-A3B and reads images on the CPU"
titleZh: "NoTensorStrata 加入 Qwen4-35B-A3B，默认用 CPU 读图"
editorial: {"score": 74, "tier": "standard", "audience": "core"}
published: "2026-12-07T20:00:44+08:00"
sources: [{"title": "fgroo/NoTensorStrata", "url": "https://github.com/fgroo/NoTensorStrata"}]
---
<p lang="zh-CN">NoTensorStrata 在 12 月 5 日的更新中加入了 Qwen4-35B-A3B，并默认用 CPU 读取图像。项目 README 称，图像读取器本身不占显存。对只有 16 GB 显存、想给本地模型传图的用户来说，这意味着图像读取不会再和模型争用这部分空间。<a href="https://github.com/fgroo/NoTensorStrata">项目文档</a></p>

<p lang="en">NoTensorStrata added Qwen4-35B-A3B in its December 5 update and enabled a CPU-based image reader by default. The project README says the reader itself uses no VRAM, leaving that memory available to the model on the 16 GB GPU. <a href="https://github.com/fgroo/NoTensorStrata">Project documentation</a></p>

<p lang="zh-CN">Qwen4-35B-A3B 对应的启动入口是 <code>notstrata q40</code>，纯文本场景可以用 <code>no-vision</code> 关闭图像读取。项目只验证过一套配有 16 GB RDNA2 显卡的整机配置，想试用时先核对仓库里的硬件清单。本文依据项目文档，未运行验证。<a href="https://github.com/fgroo/NoTensorStrata">官方仓库与硬件说明入口</a></p>

<p lang="en">The Qwen4-35B-A3B entry point is <code>notstrata q40</code>. For text-only use, <code>no-vision</code> disables the image reader. The project has validated a single system with a 16 GB RDNA2 card, so check the full hardware list before trying it. This coverage is based on the documentation, without a test run. <a href="https://github.com/fgroo/NoTensorStrata">Official repository and hardware documentation</a></p>
