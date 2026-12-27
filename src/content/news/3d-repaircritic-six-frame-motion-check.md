---
category: "models"
summaryEn: "3D-RepairCritic’s model card proposes checking two views across three motion stages, while acknowledging cases where images alone are ambiguous."
summaryZh: "3D-RepairCritic 用两个视角、三个运动时刻组成六格图，寻找静态画面容易漏掉的缺陷；模型作者也列出了图像检查的局限。"
tags: ["3d", "computer-vision", "blender"]
titleEn: "Six frames can expose a 3D defect hidden in a still image"
titleZh: "六格运动截图，让静态画面藏住的 3D 问题露出来"
editorial: {"score": 73, "tier": "standard", "audience": "adjacent"}
published: "2026-12-27T20:00:47+08:00"
sources: [{"title": "sameerkharel/3D-RepairCritic-4B-v2.0-GSPO", "url": "https://huggingface.co/sameerkharel/3D-RepairCritic-4B-v2.0-GSPO"}, {"title": "Model, dataset or Space card", "url": "https://huggingface.co/sameerkharel/3D-RepairCritic-4B-v2.0-GSPO/raw/main/README.md"}]
---
<p lang="zh-CN">冰箱门静止时看着正常，动起来却可能朝反方向打开。Sameer Kharel 的 <a href="https://huggingface.co/sameerkharel/3D-RepairCritic-4B-v2.0-GSPO/raw/main/README.md">3D-RepairCritic 官方模型卡</a>用这个例子说明一种检查方式：把两个视角在静止、中途和运动终点的画面拼成六格图，再让模型判断可能的缺陷。</p>

<p lang="en">A refrigerator door can look fine at rest and still open in the wrong direction. Sameer Kharel’s <a href="https://huggingface.co/sameerkharel/3D-RepairCritic-4B-v2.0-GSPO/raw/main/README.md">official 3D-RepairCritic model card</a> uses that example to illustrate an inspection method: arrange two camera views at rest, mid-motion and the end of motion into a six-tile contact sheet, then ask the model to identify possible defects.</p>

<p lang="zh-CN">模型卡指定的输入为 864×576 像素，每格 288×288。作者指出，仅凭图像判断网格穿插仍有歧义；小型金属把手和细微的关节问题也较难识别。项目目前聚焦室内可动家具、刚体和桌面布料，六格图适合用来提出检查线索，但对这些边界仍需要几何信息或人工复核。上述判断基于项目文档，编辑部未运行模型。</p>

<p lang="en">The model card specifies an 864×576 image with 288×288 tiles. The author notes that mesh interpenetration can remain ambiguous from images alone, while small metal handles and subtle joint problems are also difficult cases. Current coverage centers on articulated indoor furniture, rigid bodies and tabletop cloth. The contact sheet can provide leads for inspection, but those limitations still call for geometry information or human review. This account is based on the project documentation; we have not run the model.</p>
