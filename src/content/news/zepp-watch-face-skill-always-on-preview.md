---
category: "coding"
summaryEn: "The project’s mountain illustration appears in standard, always-on, and animated previews. If you want to try your own image, first check that your round Amazfit supports the required Zepp OS API level."
summaryZh: "同一张山景插画做成了普通、常亮和动画三种预览。想换成自己的照片，动手前先核对圆屏表型和 Zepp OS 兼容性。"
tags: ["amazfit", "zepp-os", "agent-skills"]
titleEn: "One mountain scene, three Amazfit watch face previews"
titleZh: "同一张山景，三种 Amazfit 表盘预览"
type: "insights"
version: "Round Amazfit watches, Zepp OS API_LEVEL 2.0+"
verified: "2026-12-11"
status: "current"
tested: false
editorial: {"score": 59, "tier": "standard", "audience": "adjacent"}
published: "2026-12-11T12:07:47+08:00"
sources: [{"title": "Show HN: Agent Skill that turns a photo into a Zepp OS watch face", "url": "https://github.com/antann/WatchFaceSkill"}]
---
<p lang="zh-CN">先打开常亮预览，看看山景背景上的时间能不能一眼读清。Antonio Annunziata 的 Zepp Watch Face Skill 在仓库里用同一张山景插画做了三种表盘预览：普通显示、常亮显示和动画。换成自己的照片后，也可以在装表前用常亮预览做同样的检查。</p>

<p lang="en">Start with the always-on preview and see whether you can read the time at a glance against the mountain backdrop. Antonio Annunziata’s Zepp Watch Face Skill repository shows the same mountain illustration in three watch face previews: standard, always-on, and animated. You can make the same legibility check with your own photo before installing the face.</p>

<p lang="zh-CN">先核对手表是否为圆屏 Amazfit，以及是否支持 Zepp OS API_LEVEL 2.0 或更高版本。项目文档要求 Python 3.9 及以上版本和 Pillow、NumPy，构建和装表还需要 Node.js 22 及以上版本与 Zepp CLI。文档建议再用模拟器或手表检查表盘，动画的流畅度和耗电尤其值得在真机上看。本文依据项目文档，未运行生成流程或安装表盘。 <a href="https://github.com/antann/WatchFaceSkill">项目与预览示例</a></p>

<p lang="en">Check that your Amazfit has a round display and supports Zepp OS API_LEVEL 2.0 or later. The project lists Python 3.9 or newer with Pillow and NumPy, plus Node.js 22 or newer and the Zepp CLI for building and installing the face. The README recommends checking the face in the simulator or on the watch. For animation smoothness and battery use, the watch itself is the most relevant check. This overview draws on the project docs, without generating or installing a watch face. <a href="https://github.com/antann/WatchFaceSkill">Project and preview examples</a></p>
