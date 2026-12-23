---
category: "agents"
summaryEn: "ARATest turns numerical research claims into checks with explicit evidence and rounding rules; the authors also report limited coverage and a false positive."
summaryZh: "ARATest 将研究中的数字主张转成带证据范围和舍入规则的检查；作者也报告了覆盖范围与误报限制。"
tags: ["research", "testing", "ai-agents"]
titleEn: "ARATest turns numerical research claims into replayable checks"
titleZh: "把论文里的数字结论变成可重放的检查"
editorial: {"score": 65, "tier": "standard", "audience": "adjacent"}
published: "2026-12-24T02:00:04+08:00"
sources: [{"title": "From Prose to Properties: Testing Research Claims with ARATest for Agent-Native Science", "url": "https://arxiv.org/abs/2610.30495"}]
---
<p lang="zh-CN">论文里的数字结论能否由底层证据支持？ARATest 的作者提出把量化主张写成可执行检查：先记录计算对象、证据范围、单位和舍入规则，再由确定性检查器返回成立、不成立或无法判定，并为违反的主张提供可重放的证据。</p>

<p lang="en">Does the evidence underneath a paper support its numerical claims? The authors of ARATest propose turning those claims into executable checks. A declaration records the operands, scope, unit of evidence, and rounding policy; a deterministic checker then returns holds, violated, or inconclusive, with a replayable witness for violations.</p>

<p lang="zh-CN">作者报告，在 33 份研究材料的 243 条主张中，他们将 54 条绑定到记录证据，判定了其中 39 条，另有 15 条无法判定。标出的结果中，两项报告错误得到原作者确认；还有一次误报源于把经过四舍五入的文字当成精确值。这个覆盖范围和误报案例说明，自动检查仍依赖人们选定证据并正确声明精度。</p>

<p lang="en">Across 33 research artifacts, the authors report binding 54 of 243 claims to recorded evidence. The checker decided 39 and left 15 inconclusive. Two reported errors were confirmed by the original authors; one flag was a false positive caused by treating rounded prose as exact. The coverage and false positive show why the checks still depend on people selecting evidence and declaring precision correctly.</p>
