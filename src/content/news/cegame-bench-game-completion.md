---
category: "coding"
summaryEn: "A benchmark across five game engines found that only 16% of agent runs reached the ending. Prototype teams can score completion and save restoration separately from integration."
summaryZh: "五引擎评测中，代码 Agent 生成的游戏只有 16% 的运行打到结局。验收原型时，可以把通关和存档恢复从集成检查中单独拿出来。"
tags: ["game-development", "coding-agents", "benchmarks"]
titleEn: "Only 16% of agent-built game runs reached the ending in a five-engine benchmark"
titleZh: "五引擎实玩评测中，AI 生成的游戏只有 16% 的运行打到结局"
editorial: {"score": 83, "tier": "standard", "audience": "core"}
published: "2026-11-29T20:32:14+08:00"
sources: [{"title": "From Code to Playable Systems: CEGame-Bench for Long-Horizon Game Creation Agents", "url": "https://arxiv.org/abs/2610.26098"}]
---
<p lang="zh-CN">在 CEGame-Bench 的评测中，代码 Agent 生成的游戏只有 16% 的运行打到了结局。预印本 v2 的作者让 Agent 从空项目和设计文档出发，分别在 Defold、Godot、Roblox Studio、Unity 和 Unreal Engine 中制作游戏。隐藏评测器通过实际游戏输入验收。Agent 拿到了大部分集成分，但通常拿不到一半的玩法分。</p>

<p lang="en">Only 16% of runs in CEGame-Bench reached the ending of the game a coding agent built. In v2 of the preprint, the authors had agents start from an empty project and a design document across Defold, Godot, Roblox Studio, Unity, and Unreal Engine. A hidden evaluator tested the games with actual gameplay inputs. Agents earned most of the integration points but typically scored less than half of the gameplay points.</p>

<p lang="zh-CN">验收原型时，可以从设计文档里抽出四条单独计分的玩家路径：启动游戏、通过关键关卡、打到结局，以及存档后退出并重进，确认进度恢复。作者还报告，加入按需求实玩和修复的 Game Completion Boost 后，三个模型的执行评测分数提高了 14.1 至 24.3 分。摘要给出的是执行评分增幅，通关率需要单独记录。</p>

<p lang="en">For prototype acceptance, pull four separately scored player paths from the design document: launch the game, clear a key level, reach the ending, and save, quit, and reopen to confirm progress was restored. The authors also report that Game Completion Boost, which uses requirements to guide playtesting and repair, raised execution-based scores by 14.1 to 24.3 points across three models. Track completion rate separately from the execution-score gains reported in the abstract.</p>
