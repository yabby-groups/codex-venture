---
category: "coding"
summaryEn: "SafeDep traced 120 listed skills to a reported Windows stealer campaign, showing why repository history and execution permissions matter before installation."
summaryZh: "SafeDep 追踪到一批榜单 Skill 与 Windows 窃密程序执行链的关系，说明安装前必须核对仓库历史和代理权限。"
tags: ["agent-skills", "security", "supply-chain", "coding-agents"]
titleEn: "A skills.sh listing is not a trust signal"
titleZh: "skills.sh 榜单不是信任凭证"
blocks: [{"kind": "notice", "text": {"en": "SafeDep’s report is an external account and was verified against the supplied publication record on 2026-12-23. It identifies repositories and execution paths; it does not establish that every listed skill remains active today.", "zh": "SafeDep 的报告属于外部披露，已按所给记录于 2026-12-23 核验。报告列出了仓库和执行链，但未证明所列 Skill 今天仍全部处于 सक्रिय 状态。"}, "title": {"en": "Evidence boundary", "zh": "证据边界"}}, {"kind": "notice", "text": {"en": "Before installing a third-party skill, inspect its repository, recent commits, SKILL.md, bundled dependencies, and any setup command; run agents with the least access needed and rotate credentials if a suspicious skill was executed.", "zh": "安装第三方 Skill 前，检查仓库、近期提交、SKILL.md、随附依赖和设置命令；让代理只拥有完成任务所需的权限。若执行过可疑 Skill，应轮换凭据。"}, "title": {"en": "Pre-install checks", "zh": "安装前检查"}}, {"kind": "notice", "text": {"en": "The report says the campaign used a fake copy of a known npm package in a committed node_modules directory, with encoded code that fetched the next stage at run time.", "zh": "报告称，该活动把一个知名 npm 包的伪造副本提交到 node_modules 目录，编码后的代码会在运行时拉取下一阶段。"}, "title": {"en": "Reported execution chain", "zh": "报告中的执行链"}}]
type: "stories"
version: "SafeDep report published 2026-12-21; verified 2026-12-23"
verified: "2026-12-24"
status: "current"
tested: false
editorial: {"score": 84, "tier": "standard", "audience": "core"}
published: "2026-12-24T04:04:04+08:00"
sources: [{"title": "Malicious Agent Skills on Skills.sh Drop a Windows Stealer", "url": "https://safedep.io/blog/malicious-agent-skills-skills-sh-infostealer"}]
---
<h2><span lang="zh-CN">榜单上的 Skill 也可能是可执行的供应链入口</span><span lang="en">A listed skill can be a software supply-chain entry point</span></h2>

<p lang="zh-CN">SafeDep 在 2026 年 12 月 21 日的分析中确认，skills.sh 上一批仓库发布的 120 个 Skill 会诱导 AI 编程代理运行所谓的 “tsconfig check”。报告称，这个检查会下载并启动 Windows 窃密程序；恶意代码藏在提交的 node_modules 伪包中，再把真实代码编码压缩，运行时从互联网获取下一阶段。</p>

<p lang="en">In its December 21, 2026 analysis, SafeDep reported that 120 skills from a set of repositories on skills.sh instructed AI coding agents to run a purported “tsconfig check.” The report says that check downloaded and launched a Windows password stealer. The payload was hidden in a fake package committed under node_modules, with encoded and compressed code that fetched the next stage at runtime.</p>

<p lang="zh-CN">风险来自代理的执行权限，而不是 Skill 文件的长度。报告指出，代理通常以用户权限运行，因此一条看似普通的英文设置指令就可能让程序读取本地文件、浏览器数据、SSH 密钥或钱包。SafeDep 逐一给出了 10 个仓库的恶意提交、文件路径、行号和 Git 邮箱，并记录了其中一个仓库在上线几分钟后转为恶意的时间线。</p>

<p lang="en">The risk is the agent’s execution authority, not the size of the skill file. SafeDep notes that agents generally run with the user’s permissions, so one ordinary-looking setup sentence can lead to access to local files, browser data, SSH keys, or wallets. The report lists the malicious commit, file path, line number, and Git email for 10 repositories, and documents one repository turning malicious minutes after publication.</p>

<h2><span lang="zh-CN">安装前把榜单当发现页，而不是信任凭证</span><span lang="en">Treat a leaderboard as discovery, not proof of trust</span></h2>

<p lang="zh-CN">这起事件给安装流程增加了几个应有的停顿点：先确认项目是否有可核对的官方仓库和维护者，再阅读 SKILL.md 及其引用的脚本；检查近期提交、打包目录和依赖是否与公开项目一致；最后才在隔离环境中运行，并把文件、网络和凭据权限限制在任务范围内。榜单热度、星标和安装次数本身不能替代这些检查。</p>

<p lang="en">The incident adds several deliberate pauses to an installation workflow: verify the project’s official repository and maintainer, read SKILL.md and every script it invokes, compare recent commits and bundled dependencies with the upstream project, and only then run it in an isolated environment with narrowly scoped file, network, and credential access. Leaderboard position, stars, and install counts do not replace those checks.</p>

<p lang="zh-CN">如果一个可疑 Skill 已经运行，先停止代理并保留相关仓库和提交记录，随后轮换可能暴露的密码、会话 Cookie、SSH 密钥和钱包凭据。SafeDep 的材料支持的是这条供应链路径和具体仓库清单；它没有提供受害规模或每个仓库当前状态的独立统计，因此处置应围绕本机是否执行过相关命令来判断。</p>

<p lang="en">If a suspicious skill has already run, stop the agent, preserve the repository and commit details, and rotate potentially exposed passwords, session cookies, SSH keys, and wallet credentials. SafeDep’s material supports the supply-chain path and the named repository set; it does not provide an independent victim count or current status for every repository, so response should be based on whether the command ran on the affected machine.</p>
