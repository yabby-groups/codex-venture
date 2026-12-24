---
category: "models"
summaryEn: "The MoGe-2 ExecuTorch card reports poor fp16 correlation, platform-specific speed trade-offs, and a non-commercial license change for the pretrained weights."
summaryZh: "MoGe-2 的 ExecuTorch 模型卡显示 fp16 相关性偏低、XNNPACK 与 Core ML 取舍明显，且预训练权重已改为非商业许可。"
tags: ["moge-2", "executorch", "core-ml", "mobile-ai", "licensing"]
titleEn: "MoGe-2 mobile builds make fp16 a risky default"
titleZh: "MoGe-2 移动端部署不该默认选择 fp16"
editorial: {"score": 85, "tier": "standard", "audience": "adjacent"}
published: "2026-12-24T10:00:26+08:00"
sources: [{"title": "mlboydaisuke/MoGe-2-ViT-S-ExecuTorch", "url": "https://huggingface.co/mlboydaisuke/MoGe-2-ViT-S-ExecuTorch"}]
---
<h2><span lang="zh-CN">MoGe-2 的移动端文件选择：fp16 更小，却可能更慢也更不准</span><span lang="en">Choosing a mobile MoGe-2 build: fp16 is smaller, but can be slower and less accurate</span></h2>

<p lang="zh-CN">MoGe-2-ViT-S 的 ExecuTorch 模型卡给出了一个反直觉取舍：XNNPACK fp32 文件为 140.8 MB，动态 int8 为 76.4 MB，而 fp16 为 96.6 MB；模型卡记录的 fp16 相关性只有 0.434851，Mac 参考延迟也高于 fp32。看到 fp16 标签不能直接推断它更快或更接近原模型。</p>

<p lang="en">The MoGe-2-ViT-S ExecuTorch model card shows a counterintuitive trade-off: the XNNPACK fp32 file is 140.8 MB, dynamic int8 is 76.4 MB, and fp16 is 96.6 MB. The reported fp16 correlation is only 0.434851, with higher reference latency on the Mac test, so an fp16 label alone does not imply a faster or more faithful build.</p>

<p lang="zh-CN">如果目标是跨平台部署，模型卡把 XNNPACK 文件定位为可移植选项；Android 使用它，而 Core ML 版本面向 iOS。Core ML 文件为 73.2 MB，模型卡在 iPhone 17 Pro 上报告其相对 XNNPACK 的中位速度约快 12 倍，但它只能在 iOS 路径运行。另一个必须纳入选型的变化是：原始预训练权重的许可已于 2026 年 12 月 11 日改为 CC BY-NC-SA 4.0，商业使用前需重新核对授权。</p>

<p lang="en">For cross-platform deployment, the card positions XNNPACK as the portable option, including Android, while the Core ML build targets iOS. The Core ML file is 73.2 MB and is reported to run about 12 times faster at the median on an iPhone 17 Pro than the XNNPACK path, but it is iOS-only. Licensing also affects the decision: the original pretrained weights changed to CC BY-NC-SA 4.0 on December 11, 2026, so commercial use requires a fresh license review.</p>
