---
category: "open-source"
summaryEn: "Relay’s README lists three endpoints for connecting Read Frog, Immersive Translate, and Pot to one host. Check which path each client expects and whether the instance requires an access token."
summaryZh: "Relay 的文档给出了三条协议路径。陪读蛙、沉浸式翻译和 Pot 可以共用一个服务地址，按客户端选择路径，并按需开启访问令牌。"
tags: ["relay-translate", "read-frog", "pot", "self-hosting"]
titleEn: "One Relay instance for Read Frog and Pot, with different endpoints"
titleZh: "陪读蛙和 Pot 共用一个 Relay 实例，各该填哪个地址？"
blocks: [{"kind": "notice", "text": {"en": "The README says leaving ACCESS_TOKEN empty makes the API public. Set an access token if you want Relay to require one from callers.", "zh": "README 注明，ACCESS_TOKEN 留空时接口公开。需要限制调用时，给 Relay 设置访问令牌。"}, "title": {"en": "Access control", "zh": "访问控制"}}]
type: "open-source"
version: "README documentation as of 2026-12-02"
verified: "2026-12-03"
status: "current"
tested: false
project: "9ba347db28f96a61359716541efd509e35000da663892e5572aa562e1822688e"
editorial: {"score": 71, "tier": "standard", "audience": "core"}
published: "2026-12-03T08:10:43+08:00"
sources: [{"title": "firice/relay-translate", "url": "https://github.com/firice/relay-translate"}]
---
<p lang="zh-CN">陪读蛙和 Pot 可以指向同一个 Relay 实例，但地址要填到不同的路径。2026 年 12 月 2 日的项目文档以 3100 端口为例：陪读蛙选 DeepLX 时填 <code>/translate</code>，选 OpenAI 兼容服务时把 Base URL 填到 <code>/v1</code>。沉浸式翻译也有这两种接法。Pot 选 DeepL 自定义接口，地址填到 <code>/v2/translate</code>。三条路径前面都接同一个 Relay 地址和端口。</p>

<p lang="en">Read Frog and Pot can point at the same Relay instance using different paths. In the project documentation checked on December 2, 2026, the examples use port 3100. For Read Frog, choose DeepLX and point it at <code>/translate</code>, or choose the OpenAI-compatible option and set the base URL to <code>/v1</code>. Immersive Translate has the same two options. In Pot, select a custom DeepL endpoint and use <code>/v2/translate</code>. All three paths share the same Relay host and port.</p>

<p lang="zh-CN">Relay 采用 MIT 许可证，README 提供 Docker Compose 和 Node.js 20+ 两种部署方式。这些接法来自项目文档，尚未用两个客户端联调。部署前还需确认上游费用以及原文会发往哪些服务。<a href="https://github.com/firice/relay-translate">Relay 官方仓库</a></p>

<p lang="en">Relay is MIT-licensed, and its README describes deployment with Docker Compose or Node.js 20 and later. The client settings come from the documentation and haven’t been tested together for this article. Before deploying, check upstream costs and which services receive the original text. <a href="https://github.com/firice/relay-translate">Official Relay repository</a></p>
