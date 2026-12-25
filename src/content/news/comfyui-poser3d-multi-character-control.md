---
category: "open-source"
summaryEn: "A beta ComfyUI editor lets creators arrange multiple characters in 3D and export camera-aligned pose, depth and mask controls. Generation templates have additional dependencies."
summaryZh: "一个 beta 阶段的 ComfyUI 编辑器可以先摆好多角色三维场景，再导出相机对齐的姿态、深度和遮罩；生成模板另有依赖。"
tags: ["comfyui", "3d", "pose-control"]
titleEn: "Arrange multiple characters in 3D before exporting ComfyUI pose controls"
titleZh: "先摆好多人的 3D 场景，再向 ComfyUI 导出姿态控制"
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2026-12-25T08:12:10+08:00"
sources: [{"title": "theCosmicCrafter/ComfyUI-Poser3D", "url": "https://github.com/theCosmicCrafter/ComfyUI-Poser3D"}]
---
<p lang="zh-CN">想在 ComfyUI 中控制多人站位和镜头关系，可以先用 <a href="https://github.com/theCosmicCrafter/ComfyUI-Poser3D">3D Poser</a> 摆出三维场景，再导出与相机视角对齐的 OpenPose 姿态、深度图和遮罩。项目于 2026 年 12 月 19 日创建；其 README 还列出了法线、着色网格、颜色 ID、关键点和元数据等输出。</p>

<p lang="en">To control where several people stand and how they relate to the camera in ComfyUI, <a href="https://github.com/theCosmicCrafter/ComfyUI-Poser3D">3D Poser</a> offers an embedded 3D scene editor that exports camera-aligned OpenPose poses, depth maps and masks. Created on December 19, 2026, the project also lists normals, shaded meshes, color IDs, keypoints and metadata among its outputs.</p>

<p lang="zh-CN">作者将项目标为 beta。核心编辑器和控制素材生成需要支持 V3 节点 API 的 ComfyUI 版本、与之兼容的 Python，以及支持 WebGL 的浏览器；生成工作流模板还依赖外部模型和第三方节点。README 建议按自己的模型组合验证模板。本文依据项目资料介绍，未运行工作流或验证生成效果。</p>

<p lang="en">The author labels the project beta. The core editor and control-output generation require a ComfyUI build with V3 node API support, a compatible Python version and a WebGL-capable browser. Generation workflow templates also depend on external models and third-party nodes, and the README advises validating them against your own model stack. This account is based on project documentation; we have not run the workflows or verified their generation results.</p>
