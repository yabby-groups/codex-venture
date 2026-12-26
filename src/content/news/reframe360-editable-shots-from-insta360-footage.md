---
category: "video"
summaryEn: "reframe360 documents an agent workflow for turning supported Insta360 recordings into editable reframed shots, while leaving timeline finishing to an editor."
summaryZh: "reframe360 的文档介绍了用代理检查和重构指定 Insta360 原片的流程，并把最终时间线制作留给剪辑软件。"
tags: ["insta360", "video", "mcp"]
titleEn: "reframe360 gives agents an editable shot file for Insta360 footage"
titleZh: "让代理从 Insta360 全景原片选镜头，再交给剪辑软件"
type: "insights"
version: "README，核查于 2026-12-26"
verified: "2026-12-27"
status: "current"
tested: false
editorial: {"score": 70, "tier": "standard", "audience": "core"}
published: "2026-12-27T06:00:48+08:00"
sources: [{"title": "joshp123/reframe360", "url": "https://github.com/joshp123/reframe360"}]
---
<p lang="zh-CN">拍完 Insta360 全景素材后，<a href="https://github.com/joshp123/reframe360">reframe360</a> 的目标是先帮创作者找出并重构可用镜头，再交给剪辑软件完成时间线。项目 README 称，代理可通过 MCP 或命令行检查原始录制文件、追踪主体，并把时间和镜头运动分别写入可编辑的 <code>shot.json</code>。</p>

<p lang="en">After a 360° shoot, <a href="https://github.com/joshp123/reframe360">reframe360</a> aims to help creators find and reframe usable shots before finishing a timeline in an editor. Its README says an agent can inspect raw recordings and track subjects through MCP or the command line, with timing and camera motion stored as separate editable curves in <code>shot.json</code>.</p>

<p lang="zh-CN">文档列出的机型为 Insta360 X4、X4 Air、X5 和 X6；导出选项包括 ProRes 422 HQ 和 H.264。项目将全景追踪、校平和重构画面与后期分工：剪辑、转场、字幕等仍交给 DaVinci Resolve 或其他剪辑软件。该项目采用 MIT 许可；这些能力来自项目文档，本站未运行验证。</p>

<p lang="en">The documented camera models are the Insta360 X4, X4 Air, X5, and X6; export options include ProRes 422 HQ and H.264. The project assigns spherical tracking, leveling, and reframing to reframe360, while leaving cuts, transitions, and titles to DaVinci Resolve or another editor. The project is MIT-licensed. These capabilities are described in its documentation; we have not run it.</p>
