---
category: "open-source"
summaryEn: "The open-source yen project uses a sandbox to illustrate how repeated searches can distinguish changing game values from identical ones."
summaryZh: "开源项目 yen 提供沙盒，展示如何通过反复搜索，把发生变化的游戏数值从相同数值中区分出来。"
tags: ["yen", "agent-skill"]
titleEn: "yen offers a sandbox for finding changing values in offline games"
titleZh: "yen 用沙盒演示如何找到离线游戏里变化的数值"
editorial: {"score": 58, "tier": "standard", "audience": "adjacent"}
published: "2026-12-30T00:00:16+08:00"
sources: [{"title": "jojo-shenanigans/yen", "url": "https://github.com/jojo-shenanigans/yen"}]
---
<p lang="zh-CN">离线游戏里，当前生命值和生命值上限可能都显示为 100。受伤后只有当前值降到 75，再按变化后的数值搜索，就可以缩小内存中的候选范围。开源命令行工具 <a href="https://github.com/jojo-shenanigans/yen">yen</a> 的 README 用这个例子解释了它的扫描思路。</p>

<p lang="en">In an offline game, current and maximum health might both show 100. After a hit, only current health drops to 75; searching again for the changed value narrows the candidates in memory. The README for the open-source command-line tool <a href="https://github.com/jojo-shenanigans/yen">yen</a> uses this example to explain its scanning approach.</p>

<p lang="zh-CN">项目提供一个无需运行游戏的沙盒：README 要求先构建 yen 和 yen-sandbox，并将两者加入 PATH，再在空目录中开始演示。项目还提供 Agent Skill 入口；v0.3.1 发布页面提供 Windows x64 命令行工具和独立 Skill 下载。README 建议自动化编辑前先阅读兼容性约定。本介绍基于项目文档，未运行沙盒。</p>

<p lang="en">The project includes a sandbox for trying the idea without a game. Its README says to build yen and yen-sandbox, add both to PATH, and start the demonstration in an empty directory. It also links to an Agent Skill; the v0.3.1 release page offers a Windows x64 CLI and a standalone skill. The README recommends reading the compatibility contract before automating edits. This account is based on project documentation; the sandbox was not run.</p>
