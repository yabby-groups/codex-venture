---
category: "agents"
summaryEn: "QAT’s documentation distinguishes mediated scope checks and tamper-evident records from hard isolation, giving developers concrete limits to consider."
summaryZh: "QAT 在文档中区分了经由工具的范围检查、可检测篡改的记录与硬隔离，便于开发者判断审计工具的边界。"
tags: ["agents", "audit", "open-source"]
titleEn: "QAT spells out the limits of its agent audit trail"
titleZh: "Agent 操作记录能证明什么？QAT 把信任边界写在首页"
type: "open-source"
version: "README accessed 2026-12-21"
verified: "2026-12-21"
status: "current"
tested: false
project: "eaa9da900dcc8ee416f37a544114d3dc3ce2c02550929e1cc9a3821bc5c90ead"
editorial: {"score": 74, "tier": "standard", "audience": "core"}
published: "2026-12-21T22:00:47+08:00"
sources: [{"title": "Yousofalali/qat", "url": "https://github.com/Yousofalali/qat"}]
---
<p lang="zh-CN"><a href="https://github.com/Yousofalali/qat">QAT</a> 是一个旨在记录 Agent 操作和证据的开源项目。Agent 操作留痕不等于把 Agent 关进沙箱：QAT 的作者在项目首页说明，范围检查只约束经过 QAT 的路径；绕过它直接调用工具时，检查不起作用。需要硬隔离时，项目建议使用虚拟机或容器。</p>

<p lang="en"><a href="https://github.com/Yousofalali/qat">QAT</a> is an open-source project intended to record agent actions and evidence. Recording an agent’s actions is not the same as confining it to a sandbox: QAT’s author states in the project README that its scope checks apply only to paths mediated by QAT; a tool used outside those paths bypasses the checks. The project recommends a virtual machine or container when hard isolation is needed.</p>

<p lang="zh-CN">作者还提醒，记录是可检测篡改而非不可篡改：验证默认信任记录中嵌入的公钥，可以通过指定公钥固定信任对象；持有项目密钥的人仍可重新签署历史。README 称 MCP 客户端与路由器以及 Wasm 沙箱仍是预览功能。以上是项目文档对能力边界的说明，本站尚未运行验证。</p>

<p lang="en">The author also describes the records as tamper-evident, not tamper-proof: verification trusts the public key embedded in the ledger by default, although a public key can be supplied to pin the trusted key. Someone holding the project’s keys can still re-sign history. The README calls the MCP client and router and the Wasm sandbox previews. These limits come from the project documentation; we have not tested the software.</p>
