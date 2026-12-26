---
category: "open-source"
summaryEn: "A 90-frame demo illustrates both the appeal of an editable Blender reconstruction and the limits of estimating depth from one camera."
summaryZh: "一个 90 帧示例展示了视频转可编辑 Blender 场景的用途，也暴露了单目深度估计的局限。"
tags: ["blender", "3d", "video", "mac"]
titleEn: "A cup lines up in mov-to-3d’s demo, but its depth is off by 55 cm"
titleZh: "画面里的杯子对齐了，mov-to-3d 的深度却偏了 55 厘米"
type: "open-source"
version: "README, verified 2026-12-26"
verified: "2026-12-27"
status: "current"
tested: false
project: "118b5d260e769a75d6ccc67a245d11d549ac488321f26639556afdda07067178"
editorial: {"score": 74, "tier": "standard", "audience": "core"}
published: "2026-12-27T02:00:29+08:00"
sources: [{"title": "davisoare55/mov-to-3d", "url": "https://github.com/davisoare55/mov-to-3d"}]
---
<p lang="zh-CN">一段视频里的杯子在画面上对齐了，恢复出的三维深度却可能差得很远。<a href="https://github.com/davisoare55/mov-to-3d">mov-to-3d</a> 的作者在项目 README 中给出一个合成示例：90 帧中，相机和杯子的投影与画面吻合，但杯子的深度偏差约 55 厘米。</p>

<p lang="en">A cup can line up with the image throughout a video while its reconstructed 3D depth is far off. In the <a href="https://github.com/davisoare55/mov-to-3d">mov-to-3d</a> README, the author describes a 90-frame synthetic example where the camera and cup align with the image, but the cup’s depth is off by about 55 cm.</p>

<p lang="zh-CN">项目旨在从单段视频恢复相机路径、镜头参数和场景点云，并将运动物体作为独立元素带入可编辑的 Blender 场景。它面向配备 Apple 芯片的 Mac，提供 Mac 应用、Blender 插件和命令行入口。README 称，可以先检查项目附带的相机与杯子轨迹，无需下载模型；用 Blender 还能将结果保存为可编辑场景。单目视频无法可靠区分近处的小物体和远处的大物体，场景尺度也只是估计值；需要真实尺寸时，应另行测量。项目单次处理上限为 600 帧。这些是基于项目文档的介绍，尚未经过本站运行验证。</p>

<p lang="en">The project aims to recover a camera path, lens parameters and a point cloud from a single video, then bring moving objects into an editable Blender scene as separate elements. It targets Macs with Apple silicon and offers a Mac app, Blender add-on and command-line interface. The README says users can inspect the included camera and cup tracks without downloading models, and save the result as an editable scene with Blender. A single camera cannot reliably distinguish a small nearby object from a large distant one, and scene scale is estimated; measure something in the real scene when true dimensions matter. Runs are limited to 600 frames. This description is based on the project documentation; Codex Venture has not run it.</p>
