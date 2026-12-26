---
category: "open-source"
summaryEn: "A Sculptis example checks a four-hole plate with a cross-section assertion, showing how a scripted model can carry a structural check alongside its geometry."
summaryZh: "Sculptis 用截面断言检查四孔板件，展示了如何把一项结构检查写进建模脚本。"
tags: ["3d", "modeling", "agents"]
titleEn: "Sculptis puts a geometry check in the modeling script"
titleZh: "给 AI 写的 3D 模型加一道检查：Sculptis 的四孔板示例"
type: "insights"
version: "README，核查于 2026-12-26"
verified: "2026-12-27"
status: "current"
tested: false
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2026-12-27T06:00:48+08:00"
sources: [{"title": "QromaDigital/sculptis", "url": "https://github.com/QromaDigital/sculptis"}]
---
<p lang="zh-CN"><a href="https://github.com/QromaDigital/sculptis">Sculptis</a> 的一个示例用脚本制作带四个孔的板件，并在建模时断言截面应有五条轮廓：一条外轮廓，加上四个孔。对使用编程代理制作参数化模型的人来说，这提供了一种检查结构的思路，而不必只看渲染图。</p>

<p lang="en">One <a href="https://github.com/QromaDigital/sculptis">Sculptis</a> example scripts a plate with four holes and asserts that a cross-section has five loops: the outside boundary plus the four holes. For someone using a coding agent to create a parameterized model, it illustrates a way to check structure instead of relying on the rendered image alone.</p>

<p lang="zh-CN">项目 README 将 Sculptis 描述为面向代理和脚本的 3D 建模与渲染引擎，称它提供独立 Windows 程序，也可在浏览器运行。项目采用 MIT 许可。上述示例和平台信息来自项目文档，本站未运行验证；单个截面断言也不能替代对整个模型的检查。</p>

<p lang="en">The README describes Sculptis as a 3D modeling and rendering engine for agents and scripts, available as a standalone Windows program and in a browser. It is MIT-licensed. The example and platform details come from the project documentation; we have not run it, and a single cross-section assertion cannot check an entire model.</p>
