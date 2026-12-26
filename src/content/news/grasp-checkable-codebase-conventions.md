---
category: "coding"
summaryEn: "Grasp proposes turning existing code conventions into rules for agents and CI to check. Its README also explains why structural checks still need human review and behavioral tests."
summaryZh: "grasp 尝试把现有代码约定变成代理和 CI 可检查的规则；项目也说明了结构检查为何仍需要人工审查和行为测试。"
tags: ["coding-agents", "ci", "open-source"]
titleEn: "Grasp turns codebase conventions into rules agents and CI can check"
titleZh: "把代码约定变成编程代理和 CI 都能检查的规则"
type: "insights"
version: "Project README as supplied, verified 2026-12-26"
verified: "2026-12-27"
status: "current"
tested: false
editorial: {"score": 72, "tier": "standard", "audience": "core"}
published: "2026-12-27T04:05:19+08:00"
sources: [{"title": "Show HN: Grasp – Extract codebase .md files into actionable rules", "url": "https://github.com/GidiGumDrop/grasp"}]
---
<p lang="zh-CN">项目约定写在 Markdown 里，编程代理未必每次都会遵守。<a href="https://github.com/GidiGumDrop/grasp">grasp</a> 的作者提出另一种做法：从现有代码中推导约定，把它们写成可检查的规则，让代理在编辑前读取，再由 CI 在编辑后检查。</p>

<p lang="en">A coding agent may not consistently follow project conventions written in Markdown. The author of <a href="https://github.com/GidiGumDrop/grasp">grasp</a> proposes another approach: infer conventions from existing code and express them as checkable rules that an agent reads before editing and CI checks afterward.</p>

<p lang="zh-CN">作者给出的例子是限制 Redis 的直接导入：只有指定文件可以导入它。这样的规则能检查代码结构，但不能证明程序行为正确。README 特别指出，检查认证调用是否可达，不等于验证它是否拒绝了正确的请求；生成规则及其示例仍需人工审查。以上是对项目资料的介绍，本站未运行测试。</p>

<p lang="en">One example from the author restricts direct Redis imports to a designated file. A rule like that can check code structure, but it cannot prove the program behaves correctly. The README points out that checking whether an authentication call is reachable does not establish whether it rejects the right requests; generated rules and their examples still need human review. This is a description of the project materials; we have not run it.</p>
