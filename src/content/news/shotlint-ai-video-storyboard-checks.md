---
category: "open-source"
summaryEn: "ShotLint-AI’s documentation describes checks for conflicting camera directions, timing and continuity before video generation; its detection performance remains unverified."
summaryZh: "ShotLint-AI 的文档提出在视频生成前检查镜头矛盾、时长和连续性；工具的实际检出效果尚未验证。"
tags: ["ai-video", "storyboards", "open-source"]
titleEn: "ShotLint-AI Checks Storyboards for Conflicting Camera Directions"
titleZh: "生成视频前，ShotLint-AI 先检查分镜里的镜头矛盾"
type: "open-source"
version: "README as verified 2026-12-15"
verified: "2026-12-15"
status: "current"
tested: false
project: "7efd322163c50cf90704cfabe9a525cf449a8b55b9726f3f52f008fcd12f0869"
editorial: {"score": 70, "tier": "standard", "audience": "core"}
published: "2026-12-15T18:00:18+08:00"
sources: [{"title": "cuijinshui-hub/shotlint-ai", "url": "https://github.com/cuijinshui-hub/shotlint-ai"}]
---
<p lang="zh-CN">一段分镜写着“固定机位”，另一句却要求“手持晃动”；镜头时长相加也可能与总时长不符。ShotLint-AI 的 README 将这些列为生成前要检查的问题，目标是先检查视频提示词或分镜脚本的内部一致性，再决定是否送去生成。</p>

<p lang="en">A storyboard might call for a static camera and handheld shake at the same time, or its segment durations might not add up. ShotLint-AI’s README lists these as problems to check before sending a video prompt or storyboard for generation.</p>

<p lang="zh-CN">项目作者还列出了道具动作逻辑和跨片段连续性等检查目标，并提供中文和英文报告命令。项目采用 MIT 许可；README 中的 PyPI 安装命令仍注明要等发布后才能使用。以上是基于项目文档的介绍，尚未验证工具的实际检出效果，也不能据此判断它能节省多少生成费用。<a href="https://github.com/cuijinshui-hub/shotlint-ai">查看项目</a></p>

<p lang="en">The author also lists prop action logic and continuity across segments as checking targets, with commands for Chinese and English reports. The project is MIT licensed, and its README says the PyPI installation command applies once the package is published. This description is based on the documentation; the tool’s detection performance and any savings in generation costs have not been tested. <a href="https://github.com/cuijinshui-hub/shotlint-ai">View the project</a>.</p>
