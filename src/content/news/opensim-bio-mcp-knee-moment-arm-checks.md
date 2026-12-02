---
category: "open-source"
summaryEn: "An unofficial OpenSim pre-alpha shows how to flag moment-arm discrepancies across a 12-muscle knee-flexion sweep. Its scope is limited to musculoskeletal geometry."
summaryZh: "非官方 OpenSim 项目的预览版给出一个 12 块肌肉的屈膝扫描示例，把两种力臂算法对不上的姿势标出来，供研究者复查。"
tags: ["opensim", "biomechanics", "parameter-sweeps"]
titleEn: "An OpenSim knee sweep flags where two moment-arm calculations disagree"
titleZh: "一次 OpenSim 屈膝扫描，标出两种力臂算法对不上的姿势"
type: "open-source"
version: "0.1.0.dev0 pre-alpha · OpenSim 4.6 on macOS arm64 (maintainer-reported test)"
verified: "2026-12-02"
status: "current"
tested: false
project: "9efd2216798f45e8f960d4655a2036c624fe9c0847bf21ec38eaca8d983a7d42"
editorial: {"score": 67, "tier": "standard", "audience": "vertical"}
published: "2026-12-02T08:00:44+08:00"
sources: [{"title": "jrayo/opensim-bio-mcp", "url": "https://github.com/jrayo/opensim-bio-mcp"}]
---
<p lang="zh-CN">让 Agent 跑一遍屈膝角度扫描时，opensim-bio-mcp 的示例还会逐行核对两种力臂计算。项目 README 用 Rajagopal 2016 模型把右膝从 0° 扫到 110°，设定三组髋部和踝部条件，记录 12 块肌肉的肌肉–肌腱单元长度和膝关节力臂。它用相邻角度的长度变化近似求导，再与 OpenSim 直接返回的力臂比较。</p>

<p lang="en">The opensim-bio-mcp knee-flexion example checks two moment-arm calculations row by row. As described in the README, it sweeps the right knee from 0° to 110° in the Rajagopal 2016 model under three hip and ankle conditions, recording musculotendon lengths and knee moment arms for 12 muscles. It estimates the moment arm from changes in length between nearby angles and compares that estimate with the value returned directly by OpenSim.</p>

<p lang="zh-CN">文档指出，肌肉路径绕过几何体时，两种算法可能给出不同结果。示例会标记分歧行，便于回到具体姿势复核。这是使用官方 Python 绑定的非官方项目，可通过 Python 库、命令行或本地 MCP 服务访问。维护者报告在 Apple Silicon Mac 上用 OpenSim 4.6 测试过预览版 0.1.0.dev0。该版本只覆盖肌肉骨骼几何，力、肌肉激活和动力学仍需现有流程。本文依据文档，未复现实验。<a href="https://github.com/jrayo/opensim-bio-mcp">项目仓库</a>。</p>

<p lang="en">The docs identify muscle paths that wrap around geometry as a case where the calculations can disagree. The example flags those rows so researchers can revisit the corresponding postures. This unofficial project uses the official Python bindings and exposes them through a Python library, a CLI, and a local MCP server. The maintainer reports testing the 0.1.0.dev0 pre-alpha with OpenSim 4.6 on an Apple Silicon Mac. This version covers musculoskeletal geometry only. Forces, muscle activation, and dynamics still require a separate workflow. We reviewed the docs without rerunning the sweep. <a href="https://github.com/jrayo/opensim-bio-mcp">Project repository</a>.</p>
