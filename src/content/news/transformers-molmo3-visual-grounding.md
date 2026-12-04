---
category: "open-source"
summaryEn: "Transformers 5.26.0 adds Ai2’s Molmo3 family, giving annotation prototypes three outputs to try: object locations, tracks across video frames, and segmentation."
summaryZh: "Transformers 5.26.0 接入 Ai2 的 Molmo3。做素材标注原型时，可以按需试用点定位、跨帧追踪和分割。"
tags: ["transformers", "molmo3"]
titleEn: "Transformers adds Molmo3 for pointing to and tracking objects in video"
titleZh: "Transformers 接入 Molmo3，可在视频里定位和追踪物体"
editorial: {"score": 75, "tier": "standard", "audience": "core"}
published: "2026-12-04T12:00:06+08:00"
sources: [{"title": "Release v5.26.0", "url": "https://github.com/huggingface/transformers/releases/tag/v5.26.0"}]
---
<p lang="zh-CN">Hugging Face Transformers 在 12 月 4 日发布的 5.26.0 版中加入了 Ai2 的 Molmo3 视觉语言模型系列。据发布说明，Molmo3 接受单张图、多张图或视频，并能输出定位标记，让下游程序拿到物体在画面里的位置。</p>

<p lang="en">Hugging Face Transformers 5.26.0, released December 4, adds support for Ai2’s Molmo3 family of vision-language models. According to the release notes, Molmo3 accepts a single image, multiple images, or video and can emit grounding tokens that downstream software can use to locate objects in the frame.</p>

<p lang="zh-CN">给素材做标注时，可以按需要的结果选功能。只想在一帧里标出杯子在哪，就试点定位。想在后续帧里继续找到同一个杯子，就试视频追踪。需要标出杯子覆盖的区域，就试分割。发布页提供模型文档入口。实际精度和本地运行所需的硬件资源仍需用自己的素材和设备验证。<a href="https://github.com/huggingface/transformers/releases/tag/v5.26.0">官方发布说明</a></p>

<p lang="en">For an annotation prototype, start with the output you need. Use pointing to mark where a cup is in one frame, tracking to follow that same cup across frames, or segmentation to mark the area it occupies. The release page links to the model documentation. Check accuracy on your own footage and measure resource use on your target hardware. <a href="https://github.com/huggingface/transformers/releases/tag/v5.26.0">Official release notes</a></p>
