---
category: "open-source"
summaryEn: "Sculta gives agents a declarative language for polyhedral modeling, with a documented example that specifies GLB, PNG and SVG outputs."
summaryZh: "Sculta 用声明式语言描述多面体模型，文档示例展示了如何指定 GLB、PNG 和 SVG 输出。"
tags: ["sculta", "3d-modeling", "ai-agents", "open-source"]
titleEn: "Sculta gives AI agents a declarative route to 3D meshes"
titleZh: "Sculta 让 AI 代理用声明式代码描述 3D 网格"
type: "open-source"
version: "README verified 2026-12-14"
verified: "2026-12-14"
status: "current"
tested: false
project: "e3d1e773220085d6be1a01f04d44fe3525ae738b0ab8fb5bbd6cb81e61645df8"
editorial: {"score": 68, "tier": "standard", "audience": "core"}
published: "2026-12-14T16:00:36+08:00"
sources: [{"title": "wrong-nebula/sculta", "url": "https://github.com/wrong-nebula/sculta"}]
---
<p lang="zh-CN">让 AI 代理生成简单 3D 网格时，<a href="https://github.com/wrong-nebula/sculta">Sculta</a> 提供了一种声明式路线：用项目自己的 Sculta-Pipe 描述模型，再通过命令行生成文件。项目 README 中的示例从一个盒体开始，指定导出 GLB 模型、PNG 预览和 SVG 图形。</p>

<p lang="en">For AI agents generating simple 3D meshes, <a href="https://github.com/wrong-nebula/sculta">Sculta</a> offers a declarative approach: describe a model in its Sculta-Pipe language, then use the command line to produce files. The project’s README example starts with a box and specifies a GLB model, PNG preview and SVG drawing as outputs.</p>

<p lang="zh-CN">项目作者将 Sculta 描述为纯 Rust 的无界面多面体建模引擎，并提供 CLI、WASM 和 MCP 服务端入口；MCP 是让代理连接外部工具的一种协议。它聚焦网格建模、布尔运算和预览，不能据此视为完整桌面 3D 工作流的替代品。项目声明采用 GPL-3.0-or-later；这些能力来自文档，编辑部尚未运行或验证其性能比较。</p>

<p lang="en">The authors describe Sculta as a headless polyhedral modeling engine written in Rust, with CLI, WASM and MCP server entry points. MCP is a protocol that lets agents connect to external tools. Its stated focus is mesh modeling, Boolean operations and previews; that does not establish it as a replacement for a complete desktop 3D workflow. The project declares GPL-3.0-or-later licensing. These capabilities come from its documentation; we have not run it or verified its performance comparisons.</p>
