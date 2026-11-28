---
category: "image"
summaryEn: "Tests on three hand estimators found that local skin deformation more than doubled the area touching the object with little change in pose. Contact area gives grasp geometry a separate check from joint accuracy."
summaryZh: "预印本在三种手部估计器上发现，局部皮肤形变能让接触面积增至两倍以上，姿态几乎不动。验收抓取网格时，可以把贴合程度和关节精度分开看。"
tags: ["3d-vision", "hand-object-interaction", "meshes"]
titleEn: "Deforming a 3D hand’s skin more than doubled contact with the object"
titleZh: "让三维手部网格的皮肤变形，抓取接触面积增至两倍以上"
editorial: {"score": 70, "tier": "standard", "audience": "vertical"}
published: "2026-11-29T04:15:42+08:00"
sources: [{"title": "Beyond Rigid Hands: Deforming Skin into Contact-Consistent Hand Meshes", "url": "https://arxiv.org/abs/2611.31950"}]
---
<p lang="zh-CN">在三种已发表的手部估计器上，一项预印本报告，允许手部网格的皮肤变形后，贴在物体表面的皮肤面积增至原来的两倍以上，手部姿态变化很小。方法先微调手腕和手指关节，再让物体附近的皮肤贴合表面，同时约束形变在相邻时刻保持一致。<a href="https://arxiv.org/abs/2611.31950">arXiv 预印本</a></p>

<p lang="en">Across three published hand estimators, a preprint reports that letting the hand mesh deform more than doubled the area of skin touching the object, with little change in hand pose. The method makes small adjustments to the wrist and finger joints, then deforms nearby skin to fit the object surface and keeps the deformation consistent over time. <a href="https://arxiv.org/abs/2611.31950">arXiv preprint</a></p>

<p lang="zh-CN">形变只作用于已经靠近物体的皮肤。为补上估计结果留下的接触缺口，作者还训练了一个轻量预测头，用预测的接触位置引导形变。检查抓杯镜头里的悬空或穿模时，可以分开看关节姿态和表面接触。指尖已经靠近杯壁时，接触后处理就值得单独评估。</p>

<p lang="en">The deformation only reaches skin already near the object. To close contact gaps left by the estimator, the authors also trained a lightweight prediction head to guide deformation toward expected contact points. When checking a cup-grasp sequence for gaps or intersections, inspect joint pose and surface contact separately. If the fingertips are already near the cup, contact refinement is worth evaluating on its own.</p>
