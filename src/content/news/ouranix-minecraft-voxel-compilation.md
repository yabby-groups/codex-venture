---
category: "open-source"
summaryEn: "A stair can occupy the right cell and still be unusable. The Ouranix maintainers trace their move from voxel diffusion to a local Rust engine with structural checks and schematic verification."
summaryZh: "楼梯放对格子也可能走不通。Ouranix 维护者回顾了体素扩散遇到的麻烦，并在新引擎里加入结构检查和图纸校验。"
tags: ["minecraft", "rust", "voxel"]
titleEn: "Ouranix lets agents plan Minecraft builds and a compiler place the blocks"
titleZh: "Ouranix 让 Agent 规划《Minecraft》建筑，由编译器摆方块"
type: "open-source"
version: "Project README reviewed 2026-12-10"
verified: "2026-12-10"
status: "current"
tested: false
project: "cba0c5a8f3b11458ac018e16fec4cb600ed5a4b5ecd5b674c4bd8c243099e593"
editorial: {"score": 80, "tier": "standard", "audience": "core"}
published: "2026-12-10T20:00:37+08:00"
sources: [{"title": "ChthollySeniorious1105/ouranix", "url": "https://github.com/ChthollySeniorious1105/ouranix"}]
---
<p lang="zh-CN">在《Minecraft》里，楼梯占对了格子，朝向或上下半部的状态仍可能出错。Ouranix 维护者在项目 README 里回顾了此前训练的四代体素扩散模型。据他们观察，哪怕只有 2% 到 3% 的体素噪声，也足以破坏楼梯状态、屋脊和室内通行。</p>

<p lang="en">A Minecraft stair can occupy the right cell and still face the wrong way or sit in the wrong half of the block. In the project README, the Ouranix maintainers look back on four generations of voxel diffusion models they trained. They report that even 2–3% voxel noise was enough to disrupt stair states, roof ridges, and walkable interiors.</p>

<p lang="zh-CN">Ouranix 把建筑规划交给 Agent，由本地 Rust 引擎按固定规则生成方块。文档列出了结构审计、自动修复，以及对 <code>.litematic</code> 和 <code>.schem</code> 两种图纸格式的独立导出校验。可以从仓库里的江南庭院和哥特式尖塔教堂示例看起。上述实验观察来自维护者自述，本刊未运行引擎。<a href="https://github.com/ChthollySeniorious1105/ouranix">Ouranix 项目仓库</a></p>

<p lang="en">Ouranix gives the agent the architectural plan and lets a local Rust engine place blocks according to fixed rules. The documentation lists structural audits, automatic repair, and independent export verification for <code>.litematic</code> and <code>.schem</code> schematics. The repository showcases a Jiangnan courtyard and a Gothic spire cathedral. The diffusion results come from the maintainers’ account, and we did not run the engine. <a href="https://github.com/ChthollySeniorious1105/ouranix">Ouranix repository</a></p>
