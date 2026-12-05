---
category: "coding"
summaryEn: "A half-hidden key gave the developer of Playtest Poltergeist a concrete way to define visibility and specify what a level edit must preserve."
summaryZh: "一把露出一半的钥匙，让 Playtest Poltergeist 的开发者在开写前定下了可见性的口径，也给回放规格留下了一个可检查的例子。"
tags: ["kiro", "game-development", "acceptance-criteria"]
titleEn: "Before editing the level, specify what the replay must preserve"
titleZh: "先定一条回放规则：改关卡时保住原始试玩记录"
type: "workflows"
version: "Playtest Poltergeist · Kiroween 2026"
verified: "2026-12-05"
status: "current"
tested: false
editorial: {"score": 84, "tier": "standard", "audience": "core"}
published: "2026-12-05T08:04:17+08:00"
sources: [{"title": "Vibe code the fun part, spec the part that can't drift", "url": "https://dev.to/bangerzai/vibe-code-the-fun-part-spec-the-part-that-cant-drift-25cc"}]
---
<p lang="zh-CN">把一把钥匙挪出遮挡后，回放里的玩家理应比原来多看到一点。但如果这次编辑也改写了那段试玩记录，两幅画面即使都看着正常，也失去了可比性。Playtest Poltergeist 的开发者 bangerzai 把这条规则写进了 Kiro 的规格：关卡编辑可以改变回放画面中可见的内容，原始试玩记录必须保留。<a href="https://dev.to/bangerzai/vibe-code-the-fun-part-spec-the-part-that-cant-drift-25cc">开发者自述</a></p>

<p lang="en">Move a key out from behind an obstacle and more of it should appear in the replay. If the edit also rewrites the recorded playthrough, both views can look plausible while the comparison is already broken. That was the rule Playtest Poltergeist developer bangerzai put in the Kiro spec: level edits can change what’s visible in the replay, and the original playtest recording must stay intact. <a href="https://dev.to/bangerzai/vibe-code-the-fun-part-spec-the-part-that-cant-drift-25cc">Developer’s account</a></p>

<p lang="zh-CN">开写前，bangerzai 让 Kiro 找出一处足以改变关卡设计者判断的歧义。Kiro 问的是，露出一半的钥匙算不算可见？作者据此把结果分为完全绘出、部分绘出、完全被遮挡和画面外。每一档都描述屏幕上发生了什么，至于玩家有没有留意到钥匙，仍要另找证据。</p>

<p lang="en">Before coding, bangerzai asked Kiro to find an ambiguity that could change a level designer’s conclusion. Kiro asked whether a half-hidden key counted as visible. The author settled on four states: fully drawn, partly drawn, fully covered, and outside the view. Each describes what appeared on screen. Whether the player noticed the key is a separate question.</p>

<p lang="zh-CN">把这条规则变成验收例子时，先保留一段原始录像，选一帧钥匙被遮住一部分的画面，再移开遮挡物，用同一份录像回到同一时刻。写下两条预期：可见性从部分绘出变为完全绘出，保存的原始试玩记录与编辑前一致。这个例子来自作者描述的设计规则，是可采用的验收方案，未做运行验证。</p>

<p lang="en">To turn that rule into an acceptance case, save a reference recording and pick a frame where the key is partly covered. Move the obstruction and return to the same instant using the same recording. Check that visibility changes from partly drawn to fully drawn and that the saved playtest data matches the original. This proposed check is based on the author’s design account and has not been run for this article.</p>
