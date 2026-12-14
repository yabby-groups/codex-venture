---
category: "coding"
summaryEn: "A blind review of deliberately planted bugs can test whether an AI reviewer’s clean verdict should count toward an automated stopping rule."
summaryZh: "先让审查员盲查预埋漏洞，再决定是否把「只有小问题」计入自动停止条件；作者的做法也有明确的证明边界。"
tags: ["ai-code-review", "testing", "agents"]
titleEn: "Plant a bug before trusting an AI reviewer’s clean verdict"
titleZh: "先埋一个漏洞，再相信 AI 审查员说的「没有问题」"
type: "workflows"
version: "Autopilot workflow described December 2026"
verified: "2026-12-14"
status: "current"
tested: false
editorial: {"score": 80, "tier": "standard", "audience": "core"}
published: "2026-12-14T16:07:00+08:00"
sources: [{"title": "I plant bugs in my AI's code to check whether its reviewer is actually reading", "url": "https://dev.to/vobank/i-plant-bugs-in-my-ais-code-to-check-whether-its-reviewer-is-actually-reading-5dd7"}]
---
<p lang="zh-CN">当 AI 代码审查员连续说「只有小问题」时，可以先考它一次，再决定是否停止。Autopilot 作者 Volodymyr Babaikin 描述的做法是：在即将确认审查收敛的那一轮，让另一个 Agent 在项目副本中埋入一两个严重但贴近现实的漏洞，再让不知情的审查员检查。</p>

<p lang="en">When an AI code reviewer repeatedly reports only minor issues, a hidden test can help decide whether to stop. Autopilot author Volodymyr Babaikin describes turning the review that would confirm convergence into a blind test: another agent plants one or two realistic, major-severity bugs in a project copy, and the reviewer inspects it without being told.</p>

<p lang="zh-CN">这个流程把预埋答案记录在项目外，再将副本导出为只有一次提交的新仓库，避免审查员通过历史记录对照真实代码。评分时，一条发现须达到 minor 或更高严重程度，并指出对应文件以及漏洞中的具体标识符，或距漏洞三行以内的位置；泛泛提到「错误」不算命中。未匹配预埋漏洞的发现仍按真实代码问题处理。</p>

<p lang="en">The process records the planted answers outside the project and exports the copy as a new repository with a single commit, leaving no history to compare against the real code. A finding counts if it is rated minor or worse and names the file plus a specific identifier from the bug or a line within three lines of it; a generic reference to an error does not count. Findings that do not match a planted bug are handled as issues in the real code.</p>

<p lang="zh-CN">Autopilot 要求审查员找出所有预埋漏洞，才把这次只有小问题的结论计入连续干净审查；漏掉任何一个就重置计数。团队可以借鉴隔离副本、保存答案和盲审评分来检查自己的停止条件，但通过这道测试只说明审查员抓住了所选的预埋问题，不能证明它找全了其他缺陷。这是作者对流程的描述，并非本站运行结果。</p>

<p lang="en">Autopilot counts the nits-only verdict toward its consecutive clean reviews only if the reviewer finds every planted bug; a miss resets the count. Teams can adapt the isolated copy, recorded answers and blind scoring to check their own stopping rules. Passing shows that the reviewer caught the selected planted bugs, not that it found every other defect. This is the author's account of the process, not a test run by Codex Venture.</p>
