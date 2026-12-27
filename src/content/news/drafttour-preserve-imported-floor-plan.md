---
category: "agents"
summaryEn: "DraftTour’s import skill keeps the first recognized plan alongside the corrected version and marks conflicting written dimensions."
summaryZh: "DraftTour 的导入流程把识别初稿和修订稿分开保存，并要求标记图上互相矛盾的尺寸。"
tags: ["drafttour", "agents", "document-processing"]
titleEn: "Keep the first pass when an agent reads a floor plan"
titleZh: "让 Agent 读户型图时，先留一份识别初稿"
type: "insights"
version: "DraftTour import skill, as documented 2026-12-27"
verified: "2026-12-27"
status: "current"
tested: false
editorial: {"score": 70, "tier": "standard", "audience": "core"}
published: "2026-12-27T08:00:27+08:00"
sources: [{"title": "drafttour-import", "url": "https://github.com/orcamedia/drafttour/blob/main/.agents/skills/drafttour-import/SKILL.md"}]
---
<p lang="zh-CN">把户型图导入 DraftTour 后，它的 <a href="https://github.com/orcamedia/drafttour/blob/main/.agents/skills/drafttour-import/SKILL.md">Agent skill</a> 要求先把识别生成的 <code>plan.yaml</code> 复制为 <code>plan-as-imported.yaml</code>，再对照原图修改。这样原始识别结果和修订后的方案各有一份，便于回看哪些地方被改过。</p>

<p lang="en">After a floor plan is imported into DraftTour, its <a href="https://github.com/orcamedia/drafttour/blob/main/.agents/skills/drafttour-import/SKILL.md">agent skill</a> calls for copying the generated <code>plan.yaml</code> to <code>plan-as-imported.yaml</code> before correcting it against the drawing. Keeping the first pass separate makes it possible to revisit what changed.</p>

<p lang="zh-CN">这份工作流还规定：图上书写的尺寸优先于测量值；如果两个书写尺寸互相矛盾，就保留两者、标记存疑处并告知用户。这个保留初稿、回到来源核对、显式记录冲突的顺序，也可供处理扫描文档或表格识别结果的团队借鉴。以上是项目文档描述的流程，尚未经过本站运行验证。</p>

<p lang="en">The workflow also gives written dimensions precedence over measured ones. If two written dimensions conflict, it says to preserve both, mark the doubtful value and tell the user. Teams reviewing scanned documents or extracted tables can borrow that sequence: keep the first pass, check the source and record unresolved conflicts. This is a description of the project documentation; the workflow has not been run by our editors.</p>
