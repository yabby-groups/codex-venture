---
category: "open-source"
summaryEn: "FanShape’s documentation describes a local CAD workflow for agents, from dimensioned parts to assembly interference checks."
summaryZh: "FanShape 的文档展示了智能体处理本地参数化 CAD 的路径，包括按尺寸创建零件和检查装配干涉。"
tags: ["fanshape", "cad", "agents"]
titleEn: "FanShape gives agents a route from dimensions to mechanical assemblies"
titleZh: "从尺寸到装配检查：FanShape 让智能体处理机械 CAD"
editorial: {"score": 67, "tier": "standard", "audience": "core"}
published: "2026-12-21T16:00:04+08:00"
sources: [{"title": "Fantety/FanShape", "url": "https://github.com/Fantety/FanShape"}]
---
<p lang="zh-CN">需要为电子设备设计外壳时，<a href="https://github.com/Fantety/FanShape">FanShape</a> 提供了一条让智能体处理参数化 CAD 的路径：项目 README 介绍，它可以在本地创建、检查和导出机械零件及装配体，无需图形界面。</p>

<p lang="en">For a task such as designing an electronics enclosure, <a href="https://github.com/Fantety/FanShape">FanShape</a> offers a way for agents to work with parametric CAD. Its README describes a local, headless tool for creating, inspecting and exporting mechanical parts and assemblies.</p>

<p lang="zh-CN">按项目文档的 Skill 用法，将完整的 <code>fanshape/</code> 文件夹放入智能体的 skills 目录后，可以在请求中指定零件尺寸和输出格式，无需配置 MCP。README 还列出约束草图、拉伸、装配约束和干涉检查等能力。这是基于文档的项目介绍，尚未运行或验证生成结果。</p>

<p lang="en">For the documented Skill workflow, users place the complete <code>fanshape/</code> folder in their agent’s skills directory, then specify part dimensions and an output format in the request; no MCP configuration is required. The README also lists constrained sketches, extrusions, assembly mates and interference checks. This is a documentation-based introduction; we have not run the tool or verified its output.</p>
