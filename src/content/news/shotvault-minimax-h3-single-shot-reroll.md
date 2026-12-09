---
category: "video"
summaryEn: "ShotVault’s ComfyUI template shows how a MiniMax H3 workflow is meant to redo one shot using its neighbors. Bring your own references and install the example’s companion nodes separately."
summaryZh: "ShotVault 为 MiniMax H3 提供借前后镜头重做单镜的 ComfyUI 模板。示例已清空参考素材，另需安装配套社区节点。"
tags: ["comfyui", "minimax-h3", "video-generation"]
titleEn: "ShotVault uses neighboring shots as references to redo the middle one"
titleZh: "只有中间一镜要重做，ShotVault 借前后两镜当参考"
editorial: {"score": 74, "tier": "standard", "audience": "core"}
published: "2026-12-09T18:00:44+08:00"
sources: [{"title": "AharaOoO/ComfyUI-Acheng-ShotVault", "url": "https://github.com/AharaOoO/ComfyUI-Acheng-ShotVault"}]
---
<p lang="zh-CN">一条三镜头短片只坏了中间一镜时，ShotVault 的设计是让中间那段重生成时参考前后两镜。维护者把这个功能称为双向桥接。它是面向 MiniMax H3 的 ComfyUI 自定义节点套件，仓库提供 v5.8 系列的示例工作流。<a href="https://github.com/AharaOoO/ComfyUI-Acheng-ShotVault">项目与示例工作流</a></p>

<p lang="en">When the middle shot is the only one that needs redoing, ShotVault is designed to use the preceding and following shots as references while regenerating it. The maintainers call this bidirectional bridging. The custom ComfyUI node suite targets MiniMax H3, and the repository includes a sample workflow for the v5.8 series. <a href="https://github.com/AharaOoO/ComfyUI-Acheng-ShotVault">Project and sample workflow</a></p>

<p lang="zh-CN">公开模板清空了提示词和参考素材，使用前要填入自己的内容，并单独安装示例用到的社区节点。本站未运行三镜头返工流程，接缝效果和组装时是否继续引用两侧的原文件仍待验证。</p>

<p lang="en">The public template comes with its prompts and reference assets cleared. You’ll need to supply your own and install the third-party nodes used by the example separately. We did not run a three-shot repair, so the quality of the joins and whether final assembly reuses the original neighboring files remain unverified.</p>
