---
category: "agents"
summaryEn: "A GeneXus skill documents a two-layer workflow: use a derived index to triage, then verify only the necessary official XML, with explicit gates that stop automation when evidence is unavailable."
summaryZh: "GeneXus 的一项技能文档规定了两层工作流：先用派生索引分流，再核验必要的官方 XML，并在证据不可用时通过 gate 停止自动化。"
tags: ["genexus", "xpz", "agents", "skills", "verification"]
titleEn: "A GeneXus XPZ skill makes the index a lead, not the source of truth"
titleZh: "GeneXus XPZ 技能：索引只能做线索，不能代替官方 XML"
blocks: [{"kind": "notice", "text": {"en": "The repository documentation describes a triage workflow; no independent execution record is provided in this batch.", "zh": "仓库文档描述了一个分层排查流程；本批没有提供独立执行记录。"}, "title": {"en": "Evidence boundary", "zh": "证据边界"}}, {"kind": "notice", "text": {"en": "Index hits are treated as leads. The official XML objects remain the normative source for conclusions.", "zh": "索引命中只作为线索，官方 XML 对象仍是下结论的规范来源。"}, "title": {"en": "Core rule", "zh": "核心规则"}}]
editorial: {"score": 73, "tier": "standard", "audience": "vertical"}
published: "2026-12-24T12:00:04+08:00"
sources: [{"title": "xpz-index-triage", "url": "https://github.com/GxBrasilNOficial/GeneXus-XPZ-Skills/blob/main/xpz-index-triage/SKILL.md"}]
---
<h2><span lang="zh-CN">GeneXus 的 XPZ 技能把索引定位为线索，而不是最终证据</span><span lang="en">A GeneXus XPZ skill treats its index as a lead, not final evidence</span></h2>

<p lang="zh-CN">GeneXus-XPZ-Skills 仓库中的 <a href="https://github.com/GxBrasilNOficial/GeneXus-XPZ-Skills/blob/main/xpz-index-triage/SKILL.md">xpz-index-triage</a> 将索引放在 XML 核验之前：先用从 KB 派生的索引缩小候选范围，再只打开实际需要的官方 XML。文档明确禁止仅凭索引判断功能，要求把 <code>ObjetosDaKbEmXml</code> 作为最终规范来源。</p>

<p lang="en">The <a href="https://github.com/GxBrasilNOficial/GeneXus-XPZ-Skills/blob/main/xpz-index-triage/SKILL.md">xpz-index-triage</a> skill in the GeneXus-XPZ-Skills repository places the index before XML verification: use the KB-derived index to narrow candidates, then open only the official XML files that are actually needed. Its documentation explicitly forbids concluding that a feature exists from the index alone and identifies <code>ObjetosDaKbEmXml</code> as the normative source.</p>

<h2><span lang="zh-CN">速度来自缩小范围，可信度来自停止条件</span><span lang="en">Speed comes from narrowing the search; trust comes from the stop conditions</span></h2>

<p lang="zh-CN">这个设计的实际取舍很具体：维护 KB、XPZ 包或内部代理技能的开发者可以避免对 XML 资料库做大范围扫描，但必须先通过文档要求的 <code>Test-*KbIndexGate.ps1</code> gate。若 gate 被拒绝、取消，或父层检查被阻断，文档要求停止，而不是换一种方式继续扫描。该仓库页面还警告技能文件接近 46 KB，使用者应优先读取列出的关键章节。</p>

<p lang="en">The trade-off is concrete for developers maintaining a KB, XPZ packages, or internal agent skills: broad XML scans can be avoided, but the documented <code>Test-*KbIndexGate.ps1</code> gate must pass first. If the gate is denied, cancelled, or blocked at a parent layer, the instructions say to stop rather than resume scanning through another method. The repository page also warns that the skill file is close to 46 KB and points readers to its critical sections first.</p>
