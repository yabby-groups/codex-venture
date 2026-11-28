---
category: "coding"
summaryEn: "Split a course script into fields and decide what each production document needs. A copyable bilingual example shows how one narration edit reaches both the teleprompter and the recording brief."
summaryZh: "把课程主稿拆成独立字段，再约定每份制作文档取用哪些字段。可复制的双语示例演示了如何改一句旁白，同时更新提词稿和录屏说明。"
tags: ["deterministic-parsing", "course-production", "document-generation"]
titleEn: "Keep teleprompter scripts and recording briefs in sync from one master"
titleZh: "用一份主稿同步更新提词稿和录屏说明"
blocks: [{"kind": "notice", "text": {"en": "Alger describes a prototype built around a fictional API course. The example card is an editorial adaptation of that design. The source does not report time savings on a real production.", "zh": "Alger 用一门虚构的 API 课程演示了原型。示例卡是编辑部根据这一设计编写的练习。原文未提供真实制作中的节省工时数据。"}, "title": {"en": "Scope of the example", "zh": "案例范围"}}, {"kind": "notice", "text": {"en": "1. Master script (screencast)\nNarration — Open the settings page.\nAction — Click the gear icon in the upper-right corner.\n\n2. Build both documents by hand\nTeleprompter\nOpen the settings page.\n\nRecording brief\nNarration — Open the settings page.\nAction — Click the gear icon in the upper-right corner.\n\n3. Change only the narration in the master to “Let’s start on the settings page.” Apply the same rules again.\n\nExpected teleprompter\nLet’s start on the settings page.\n\nExpected recording brief\nNarration — Let’s start on the settings page.\nAction — Click the gear icon in the upper-right corner.", "zh": "1. 主稿（录屏场景）\n旁白——打开设置页。\n操作——点击右上角的齿轮图标。\n\n2. 手动生成两份文档\n提词稿\n打开设置页。\n\n录屏说明\n旁白——打开设置页。\n操作——点击右上角的齿轮图标。\n\n3. 只把主稿中的旁白改成「我们先看设置页。」再按相同规则生成两份文档。\n\n预期提词稿\n我们先看设置页。\n\n预期录屏说明\n旁白——我们先看设置页。\n操作——点击右上角的齿轮图标。"}, "title": {"en": "Copyable example card for one screencast", "zh": "可复制示例卡：一段录屏，两份文档"}}]
type: "workflows"
version: "Ken W Alger’s course prototype, 2026-11-24"
verified: "2026-11-29"
status: "current"
tested: false
editorial: {"score": 72, "tier": "standard", "audience": "core"}
published: "2026-11-29T00:02:21+08:00"
sources: [{"title": "One Script, Four Documents", "url": "https://dev.to/kenwalger/one-script-four-documents-2lb"}]
---
<p lang="zh-CN">一句旁白改了，提词稿和录屏说明都得跟着改。Ken W Alger 的原型把旁白写在同一份结构化主稿里。主稿通过校验后，确定性解析器按预先约定的规则把同一句话放进两份文档。<a href="https://dev.to/kenwalger/one-script-four-documents-2lb">Alger 的原文</a></p>

<p lang="en">A change to one line of narration needs to reach both the teleprompter script and the recording brief. In Ken W Alger’s prototype, that line lives in a single structured master script. Once the master passes validation, a deterministic parser uses predefined rules to put the same line in both documents. <a href="https://dev.to/kenwalger/one-script-four-documents-2lb">Alger’s original article</a></p>

<p lang="zh-CN">先约定每个角色要看哪些字段。提词稿只取旁白。录屏说明取旁白和操作步骤，有演示命令或视觉提示也一并带上。动画说明取动画指令，制作总览按视频汇集构成项和预计时长。预计时长可以作为主稿里的独立字段。</p>

<p lang="en">Agree on which fields each role needs. The teleprompter takes narration alone. The recording brief takes narration and action steps, plus demo commands and visual cues when present. The animation brief takes animation directions, and the production overview lists components and estimated runtimes by video. Runtime estimates can have their own field in the master.</p>

<p lang="zh-CN">把必填字段和场景类型绑在一起。比如，录屏场景缺少操作步骤时，先补齐再生成。用示例卡手动试一遍，看看各角色拿到的内容是否合用。团队定好规则后，就可以把校验和生成交给解析器。协作者提出修改时，把改动写回主稿，再重新生成并分发。</p>

<p lang="en">Set required fields by scene type. If a screencast is missing its action steps, fill them in before generating the documents. Try the example card by hand to see whether each role gets what it needs. Once the team agrees on the rules, a parser can handle validation and generation. Apply collaborators’ edits to the master, then regenerate and redistribute the documents.</p>
