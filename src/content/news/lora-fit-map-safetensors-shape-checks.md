---
category: "open-source"
summaryEn: "The project compares adapter and base-model shapes from Safetensors headers, with explicit limits on which layouts it can check."
summaryZh: "这个项目读取 Safetensors 文件头，比较适配器与基础模型的形状，并明确列出无法检查的布局。"
tags: ["lora", "safetensors", "peft"]
titleEn: "Find LoRA shape mismatches before loading the model"
titleZh: "加载模型前，先找出 LoRA 形状不匹配的层"
type: "open-source"
version: "README; v1.0.0 downloads"
verified: "2027-01-02"
status: "current"
tested: false
project: "5e7fe5b3f1cae6d44aa44824bd6ed239d2685a6b197d6867c32b04f516ce2d85"
editorial: {"score": 74, "tier": "standard", "audience": "core"}
published: "2027-01-02T04:00:59+08:00"
sources: [{"title": "abdallah-mosulhy/lora-fit-map", "url": "https://github.com/abdallah-mosulhy/lora-fit-map"}]
---
<p lang="zh-CN">LoRA 适配器加载失败时，<a href="https://github.com/abdallah-mosulhy/lora-fit-map">LoRA Fit Map</a> 提供了一个缩小排查范围的方法：比较适配器与本地基础模型的张量形状，找出不匹配的层。作者 Abdallah Mosulhy 在项目文档中说，浏览器版和命令行版只读取 Safetensors 文件的长度前缀和文件头，权重留在磁盘上。</p>

<p lang="en">When a LoRA adapter fails to load, <a href="https://github.com/abdallah-mosulhy/lora-fit-map">LoRA Fit Map</a> offers a way to narrow the search: compare tensor shapes in the adapter and a local base model to find layers that do not fit. In the project documentation, author Abdallah Mosulhy says the browser and command-line versions read only the length prefix and header of each Safetensors file; the weights stay on disk.</p>

<p lang="zh-CN">检查范围是 F16、BF16、F32 或 F64 格式的密集二维权重。量化布局、融合投影、MoE 和 DoRA 等不在支持范围内；即使检查通过，也不能证明训练质量、分词器匹配或推理一定成功。项目提供在线检查页面和离线 HTML，这是基于文档的项目介绍，未经本站运行验证。</p>

<p lang="en">The checks cover dense two-dimensional weights in F16, BF16, F32 or F64. Quantized layouts, fused projections, MoE and DoRA are among the unsupported cases. A pass also cannot establish training quality, tokenizer alignment or successful inference. The project offers an online inspector and offline HTML; this account is based on its documentation, and we have not run it.</p>
