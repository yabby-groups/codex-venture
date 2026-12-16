---
category: "open-source"
summaryEn: "The Creator describes a shared 3D workspace where an assistant can move objects and photograph the scene before it goes to Blender or Unreal Engine."
summaryZh: "The Creator 描述了一个人和 AI 共用的 3D 工作区：助手可以移动物件、拍照检查，再由创作者将场景送往 Blender 或 Unreal Engine。"
tags: ["3d", "mcp", "creative-tools"]
titleEn: "Build a 3D scene alongside an AI assistant in The Creator"
titleZh: "在同一个 3D 场景里，让 AI 摆物件并拍照检查"
type: "open-source"
version: "README verified 2026-12-16"
verified: "2026-12-17"
status: "current"
tested: false
project: "2185c0a3e348f207864dae86cb56d92d8aa02830d771ce9ad76f86c2235f389a"
editorial: {"score": 67, "tier": "standard", "audience": "core"}
published: "2026-12-17T04:00:01+08:00"
sources: [{"title": "vftest2/the-creator", "url": "https://github.com/vftest2/the-creator"}]
---
<p lang="zh-CN">在 <a href="https://github.com/vftest2/the-creator">The Creator</a> 中，人可以在网格上摆放 3D 物件，连接的 AI 助手则能通过 MCP 在同一个场景里移动物件、调整角色姿势并拍照检查结果。MCP 是让助手调用外部工具的协议；项目把这种连接用于共享场景编辑。</p>

<p lang="en">In <a href="https://github.com/vftest2/the-creator">The Creator</a>, a person can place 3D pieces on a grid while a connected AI assistant uses MCP to move pieces, pose characters and take photos to inspect the same scene. MCP is a protocol that lets assistants use external tools; this project applies it to shared scene editing.</p>

<p lang="zh-CN">项目 README 描述的后续路径是将场景送入 Blender 渲染，或导入 Unreal Engine 作为关卡。运行需要较新的稳定版 Rust；项目称开发时使用 Rust 1.99。仓库采用 Apache-2.0 许可。这些能力来自项目方文档和展示，尚未经过本站运行验证。</p>

<p lang="en">The README describes taking a finished scene into Blender for rendering or importing it into Unreal Engine as a level. Running the program requires a recent stable Rust release; the project says it was developed with Rust 1.99. The repository is Apache-2.0 licensed. These capabilities come from the project’s documentation and demonstrations and have not been tested by this publication.</p>
