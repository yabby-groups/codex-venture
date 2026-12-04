---
category: "coding"
summaryEn: "QED pairs a locked Lean statement with a replayable proof audit. Review the statement and save its fingerprint before accepting the result."
summaryZh: "QED 把锁定的 Lean 陈述和可重放的证明审计放进同一流程。验收前先核对陈述，再独立保存指纹。"
tags: ["lean", "formal-verification", "coding-agents"]
titleEn: "Before accepting QED’s Lean proof, check what it proved"
titleZh: "QED 交来一份 Lean 证明，先核对它证明了什么"
type: "insights"
version: "QED v0.2, Lean v4.36.0 in documented CI"
verified: "2026-12-04"
status: "current"
tested: false
editorial: {"score": 81, "tier": "standard", "audience": "core"}
published: "2026-12-04T12:00:48+08:00"
sources: [{"title": "Show HN: QED – turn Claude Code into a math researcher with a formal toolchain", "url": "https://github.com/ObservedObserver/QED"}]
---
<p lang="zh-CN">QED 的 README 展示了一份 Lean 4 证明报告。报告中的六项审计全部通过，证明可以用 <code>leanchecker</code> 重放。验收这份证明时，先看锁定的 Lean 陈述。Lean 会检查证明是否成立，原猜想里的假设和结论有没有准确写进那条陈述，仍要由读者逐项核对。</p>

<p lang="en">QED’s README shows a Lean 4 proof report that passes all six audit gates and can be replayed with <code>leanchecker</code>. Start with the locked Lean statement when reviewing a result like this. Lean checks the proof against that statement. The reader still has to check that the formal statement captures the assumptions and conclusion of the original conjecture.</p>

<p lang="zh-CN">核对好陈述后，把约定的 SHA-256 指纹保存在证明助手无权写入的地方。README 提醒，能写 <code>qed-lock.json</code> 的一方也能替换锁文件。验收时可以先比对指纹，再重放审计。若流程只走到反例搜索，报告只能说明查过哪些情形。没找到反例，猜想仍待证明。本文依据 QED v0.2 文档，未运行审计。<a href="https://github.com/ObservedObserver/QED">QED 项目仓库</a></p>

<p lang="en">Once you’ve agreed on the statement, save its SHA-256 fingerprint somewhere the proving agent cannot write. The README points out that anyone with write access to <code>qed-lock.json</code> can replace the lockfile. Compare the fingerprint before replaying the audit. If the workflow stops at a counterexample search, the report tells you which cases it tried. A search that comes up empty leaves the conjecture open. This write-up draws on the QED v0.2 documentation. We did not run the audit. <a href="https://github.com/ObservedObserver/QED">QED repository</a></p>
