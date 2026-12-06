---
category: "coding"
summaryEn: "Use a recurring formatting violation to decide whether a repository rule belongs in CI. Check that it has a reliable pass condition, then weigh the cost against repeat review work."
summaryZh: "拿一条反复被违反的格式规则做判断。先验证能否稳定判定，再比较自动检查的开销和评审返工。"
tags: ["agents-md", "ci", "lint"]
titleEn: "When should an AGENTS.md rule become a CI check?"
titleZh: "AGENTS.md 的规则反复被踩，什么时候该交给 CI？"
type: "workflows"
version: "AGENTS.md and repository CI · documentation-based"
verified: "2026-12-07"
status: "current"
tested: false
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2026-12-07T04:02:26+08:00"
sources: [{"title": "Why Your AGENTS.md Rots: The 9.87% Reflex Ceiling, the D < N * C Law, and Keeping Agent Guardrails Fresh After Compaction", "url": "https://dev.to/gde/why-your-agentsmd-rots-the-987-reflex-ceiling-the-d-n-c-law-and-keeping-agent-guardrails-3dj4"}]
---
<p lang="zh-CN">如果 Agent 反复把未格式化的文件交给评审，先挑一个改动文件，看看仓库现有的格式化工具能否稳定判定通过或失败。能判定，就有机会让 CI（持续集成）在评审员接手前指出具体文件。</p>

<p lang="en">If an agent keeps sending unformatted files to review, start with one changed file. Can the repository’s formatter reliably tell whether the file passes? If so, a continuous integration (CI) check can flag the file before a reviewer has to.</p>

<p lang="zh-CN">Randal L. Schwartz 在自己的工作流台账中报告，375 条记录里有 37 次运行时工具行为偏差。这个数字只描述该工作流。原文引述读者 HAOHAOnovai 的成本比较，把编写一项确定性检查的成本和反复抽样发现问题的成本放在一起衡量。用于仓库决策时，还可以把持续维护、每次运行的开销和漏过一次后的返工算进去。<a href="https://dev.to/gde/why-your-agentsmd-rots-the-987-reflex-ceiling-the-d-n-c-law-and-keeping-agent-guardrails-3dj4">Schwartz 的原文</a></p>

<p lang="en">Randal L. Schwartz reports 37 runtime tool deviations across 375 entries in his workflow ledger. That figure describes his workflow. His article credits a reader, HAOHAOnovai, with comparing the cost of writing a deterministic check against the cost of repeatedly sampling for a defect. For a repository decision, also account for maintenance, the cost of each run, and the rework when a violation slips through. <a href="https://dev.to/gde/why-your-agentsmd-rots-the-987-reflex-ceiling-the-d-n-c-law-and-keeping-agent-guardrails-3dj4">Schwartz’s article</a></p>

<p lang="zh-CN">拿格式规则做一次小验证。准备一份符合仓库配置的文件和一份故意违反配置的文件，用同一条检查验证前者通过、后者失败。把失败后需要做的修复写进报错信息。若这项检查开销低，又能省掉反复出现的评审返工，就把它接入 CI，并在 AGENTS.md 里留下本地检查的运行说明。像「改动应易于理解」这类需要结合上下文判断的要求，可以继续交给评审。</p>

<p lang="en">Try the formatting rule on two files. Use the same check to confirm that one file following the repository configuration passes and one deliberately out of format fails. Have the failure message tell the contributor how to fix it. If the check is cheap to run and saves recurring review work, put it in CI and use AGENTS.md to show contributors how to run it locally. A rule like “keep changes easy to follow” still calls for a reviewer’s judgment.</p>
