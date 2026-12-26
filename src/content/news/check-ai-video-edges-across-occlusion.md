---
category: "video"
summaryEn: "Use a visible reference to check whether an object’s edge returns to the same shape and position after something passes in front of it."
summaryZh: "用始终可见的参照物，检查物体边缘在遮挡结束后是否回到原来的形状和位置。"
tags: ["ai-video", "editing", "continuity"]
titleEn: "Check the edge when an object reappears in an AI video"
titleZh: "AI 视频里的物体被挡住后，检查边缘是否回到原位"
type: "tutorials"
version: "JinHan's December 2026 article"
verified: "2026-12-27"
status: "current"
tested: false
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2026-12-27T00:03:40+08:00"
sources: [{"title": "Why AI Video Looks Real on Pause—and Fake the Second You Press Play", "url": "https://dev.to/jinhan/why-ai-video-looks-real-on-pause-and-fake-the-second-you-press-play-gmi"}]
---
<p lang="zh-CN">手指松开杯子时，如果被遮住的杯沿重新出现后换了形状或位置，单帧看起来可信的镜头就可能在播放时露出变形。创作者 JinHan 用这个例子提出一个检查方法：找一段应该保持不动的边缘，再比较遮挡发生前后的样子。</p>

<p lang="en">A cup can look convincing in a still frame yet appear to flex when a finger releases it and the hidden rim returns in a different shape or position. Creator JinHan suggests checking an edge that should stay fixed and comparing it before and after an occlusion.</p>

<p lang="zh-CN">先确认镜头里什么应该静止：例如杯子已经放稳、机位也没有移动。找到手指遮住杯沿之前和移开之后的画面，以始终可见的杯柄为参照，比较杯沿的形状及其相对位置；再正常播放，观察变化是否会让杯子看起来在弯曲。发现明显跳变后，可以考虑剪掉这一段或重新生成镜头。这个方法适合筛查遮挡造成的连续性问题，不能证明整个视频的运动都正确。</p>

<p lang="en">First identify what should remain still: for example, the cup is already resting on the desk and the camera is locked off. Find frames from before the finger covers the rim and after it moves away. Use the handle, if it remains visible, as a reference for the rim’s shape and relative position. Then play the shot at normal speed and watch for an apparent flex. A visible jump may justify cutting that section or regenerating the shot. This check can flag continuity problems around occlusion; it cannot establish that all motion in the video is correct.</p>
