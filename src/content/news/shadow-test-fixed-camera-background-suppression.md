---
category: "image"
summaryEn: "A workbench hole repeatedly fooled a camera rule. Two annotated clips can check whether background suppression clears that false alert while preserving alerts for real stationary targets."
summaryZh: "桌面孔洞反复触发视觉告警。用两段带标注的录像检验背景抑制，看看同点误报消失后，静止的真实目标还能不能按时触发告警。"
tags: ["computer-vision", "shadow-mode", "alert-validation"]
titleEn: "Two clips to test background suppression in fixed-camera alerts"
titleZh: "固定机位压误报前，用两段录像查漏报"
type: "workflows"
version: "Duovision deployment write-up published 2026-12-03"
verified: "2026-12-04"
status: "current"
tested: false
editorial: {"score": 79, "tier": "standard", "audience": "vertical"}
published: "2026-12-04T00:00:25+08:00"
sources: [{"title": "Отвір у столі система сприйняла за ніж", "url": "https://dev.to/duovision_317b0c717db3fa6/otvir-u-stoli-sistiema-spriiniala-za-nizh-33dl"}]
---
<p lang="zh-CN">空工作台上的一个孔，反复触发了无人看管刀具的告警。Duovision 团队在六台相机上运行这条规则时发现，孔就在正确划定的检查区内，缩小检测范围也挡不住这类误报。团队尝试把几乎总出现在同一处的检测逐渐归入背景，但当时还没有通过现场试验证实，久放的真目标会在被归入背景前触发告警。<a href="https://dev.to/duovision_317b0c717db3fa6/otvir-u-stoli-sistiema-spriiniala-za-nizh-33dl">团队复盘</a></p>

<p lang="en">A hole in an empty workbench repeatedly triggered an unattended-knife alert. Duovision’s team ran the rule on six cameras and found that the hole sat inside the intended inspection zone, where tighter zoning alone would miss the issue. The team tried gradually treating near-constant detections at a fixed spot as background. It had yet to establish in a live run that a genuine target left in place would still trigger an alert before being absorbed into the background. <a href="https://dev.to/duovision_317b0c717db3fa6/otvir-u-stoli-sistiema-spriiniala-za-nizh-33dl">Team’s write-up</a></p>

<p lang="zh-CN">团队决定在新场地先做影子运行，用录像检查系统会生成哪些告警卡，再由人核对。评审背景抑制时，可以准备两段带人工标注的录像。一段保留空台面上反复误报的位置，另一段保留真实目标在同一位置长时间静止的过程。把预期告警时刻与实际卡片逐段对照，既查空台误报有没有减少，也查真正该响的告警是否还会按时出现。</p>

<p lang="en">The team decided to start in shadow mode at its next site, reviewing the alert cards generated from footage with a human making the call. For a background-suppression review, prepare two annotated clips. One should contain the empty surface with the recurring false detection. The other should show a confirmed target holding the same position over time. Compare the expected alerts with the generated cards to see whether empty-surface alerts drop and expected alerts still arrive on time.</p>

<p lang="zh-CN">团队记录到，修正前有 70 张卡片，其中 17 张获人工确认。修正后的一周有 8 张，其中 5 张获确认。两组数字来自不同样本，只能说明各自的卡片数量。要查漏报，还得回到录像里找该告警却没有生成卡片的片段。</p>

<p lang="en">Duovision reports 70 cards before the changes, with 17 confirmed by a reviewer, and eight cards in the following week, with five confirmed. The counts come from different samples and describe the cards logged in each. To find missed alerts, review the footage for events that should have produced a card.</p>
