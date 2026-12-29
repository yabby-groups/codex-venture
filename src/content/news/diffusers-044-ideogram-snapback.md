---
category: "image"
summaryEn: "Diffusers 0.44.0 can restore unchanged pixels from the first reference image during Ideogram 4.6 dev edits, provided the dimensions match."
summaryZh: "Diffusers 0.44.0 可在 Ideogram 4.6 dev 编辑时，从首张参考图恢复未改变的像素；这一功能要求尺寸匹配。"
tags: ["diffusers", "ideogram", "image-editing"]
titleEn: "Diffusers adds a way to preserve unchanged pixels during Ideogram edits"
titleZh: "Diffusers 在 Ideogram 改图时保留未改变的像素"
editorial: {"score": 67, "tier": "standard", "audience": "core"}
published: "2026-12-29T16:00:02+08:00"
sources: [{"title": "Diffusers 0.44.0: Ideogram 4.6 dev, diffusers serve, quantization, and hybrid parallelism", "url": "https://github.com/huggingface/diffusers/releases/tag/v0.44.0"}]
---
<p lang="zh-CN">反复编辑同一张 AI 图片时，Diffusers 0.44.0 的 Ideogram 4.6 dev 管线提供了一个保留细节的默认设置：当输出与参考图尺寸匹配时，<code>snapback=True</code> 会从第一张参考图恢复未改变的像素。</p>

<p lang="en">For repeated edits to an AI image, the Ideogram 4.6 dev pipeline in Diffusers 0.44.0 has a default setting intended to preserve details: when the output and reference dimensions match, <code>snapback=True</code> restores unchanged pixels from the first reference image.</p>

<p lang="zh-CN">使用 <code>Ideogram46Pipeline</code> 编辑时，可通过 <code>reference_images=[[image]]</code> 传入参考图，并省略 <code>height</code> 和 <code>width</code> 以保持原尺寸。该功能需要安装 <code>opencv-python</code>；如果希望取得未经恢复处理的原始输出，可设置 <code>snapback=False</code>。发布说明将这项功能描述为有助于保留重复编辑中的细节，并未提供效果测试结果。</p>

<p lang="en">For an edit with <code>Ideogram46Pipeline</code>, pass the reference as <code>reference_images=[[image]]</code> and omit <code>height</code> and <code>width</code> to retain the original dimensions. The feature requires <code>opencv-python</code>; set <code>snapback=False</code> to obtain the raw output without restoration. The release notes describe the feature as helping preserve details across repeated edits, but do not provide test results.</p>
