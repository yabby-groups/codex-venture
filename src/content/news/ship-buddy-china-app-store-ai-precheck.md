---
category: "open-source"
summaryEn: "Ship-buddy’s offline source scan gives mobile teams a shared list of AI generation and sharing entry points to cross-check against what their mainland China build and backend actually enable."
summaryZh: "「上线搭子」的离线源码扫描可定位生成和分享入口，方便客户端和后端同事在中国区 App Store 提审前核对哪些功能实际开放。"
tags: ["ship-buddy", "app-store", "mobile-development", "generative-ai"]
titleEn: "Ship-buddy scans for AI entry points before a China App Store submission"
titleZh: "国区 App Store 提审前，用「上线搭子」定位 AI 功能入口"
editorial: {"score": 67, "tier": "standard", "audience": "core"}
published: "2026-11-29T09:16:14+08:00"
sources: [{"title": "mclamee/ship-buddy", "url": "https://github.com/mclamee/ship-buddy"}]
---
<p lang="zh-CN">同一套 App 源码服务多个地区时，代码里有生成按钮，国区用户却未必能点到它。新近公开的「上线搭子」（ship-buddy）提供了一个排查起点。据项目 README，<code>aigc_detect.py</code> 会在源码中定位模型名称、内容生成入口和分享入口。项目作者将它描述为只读、无需联网的 Python 脚本。<a href="https://github.com/mclamee/ship-buddy">项目仓库</a></p>

<p lang="en">When an app shares one codebase across regions, a generation button in the source may be out of reach for users in mainland China. The newly public ship-buddy project offers a starting point for checking. According to its README, <code>aigc_detect.py</code> locates model names and entry points for generating and sharing content. The project describes it as a read-only Python script that runs offline. <a href="https://github.com/mclamee/ship-buddy">Project repository</a></p>

<p lang="zh-CN">准备向中国区 App Store 提审时，可以把同一份命中清单交给客户端和后端同事。客户端核对国区用户能否进入生成或分享流程，后端核对相应路由是否启用。是否需要安全评估，仍须结合实际功能另行判断。项目采用 MIT 许可。本文依据仓库文档，未运行脚本。</p>

<p lang="en">Before submitting to the mainland China App Store, client and backend developers can work from the same list of matches. The client team can check whether users in that region can reach each generation or sharing flow, and the backend team can check whether the corresponding route is enabled. Whether a security assessment is required remains a separate decision based on the features actually available. The project uses the MIT license. This report is based on the repository documentation, with no script run.</p>
