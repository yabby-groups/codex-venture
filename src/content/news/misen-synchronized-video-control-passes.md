---
category: "open-source"
summaryEn: "Misen renders synchronized depth, normal, and pose footage from one scene script. A storyboard sheet and an animated GLB let you review the shot before installing FFmpeg for video export."
summaryZh: "Misen 用一份场景脚本生成同步的深度、法线和姿态素材。挑构图可先看九宫格分镜，检查动作和运镜可先导出动画 GLB，两种预览都不需要 FFmpeg。"
tags: ["misen", "previz", "ai-video", "3d"]
titleEn: "Misen Turns One Shot Script Into Synchronized Depth, Normal, and Pose Video"
titleZh: "Misen 用一份镜头脚本导出同步的深度、法线和姿态视频"
type: "open-source"
version: "README snapshot verified 2026-12-10"
verified: "2026-12-11"
status: "current"
tested: false
project: "7080859a3be10678a8c06559158b43d2f356bd116c2f7f6c87fb11954e731817"
editorial: {"score": 82, "tier": "standard", "audience": "core"}
published: "2026-12-11T02:00:57+08:00"
sources: [{"title": "feifeifeimoon/misen", "url": "https://github.com/feifeifeimoon/misen"}]
---
<p lang="zh-CN">在 Misen 的同一份场景脚本里调整镜头和人物动作，就能为这个镜头导出同步的灰模、深度、法线和姿态视频。灰模用来预览构图，深度记录物体离镜头的远近，法线记录表面的朝向，姿态则给出人物的骨架动作。给 AI 视频工作流准备多种控制素材时，可以让它们沿用同一套镜头和动作。</p>

<p lang="en">Change the camera and character motion in a single Misen scene script, and the tool can render synchronized clay, depth, normal, and pose videos for the shot. The clay pass previews the composition, depth records distance from the camera, normals describe which way surfaces face, and pose captures the character’s skeletal motion. That gives an AI video workflow several kinds of control footage based on the same camera and movement.</p>

<p lang="zh-CN">挑构图时，可以先导出一张九宫格分镜图。要看动作和运镜如何衔接，可以导出带骨架和相机动画的 GLB 文件。这两种预览都可在没有 FFmpeg 的环境里生成，等到要导出同步视频时再装 FFmpeg。本文依据项目文档整理，未运行示例。<a href="https://github.com/feifeifeimoon/misen">Misen 项目与示例</a></p>

<p lang="en">Start with a nine-frame storyboard sheet to compare compositions, or export an animated GLB with the skeleton and camera baked in to see how the movement plays out. Both previews work without FFmpeg, which you can install when you’re ready to export synchronized video. This write-up is based on the project documentation. We did not run the examples. <a href="https://github.com/feifeifeimoon/misen">Misen project and examples</a></p>
