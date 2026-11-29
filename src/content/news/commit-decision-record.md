---
category: "open-source"
summaryEn: "An MIT-licensed template keeps current design rules in project docs and puts the reasoning in the commit that implements each decision. Teams that squash-merge need to check what survives in the final commit message."
summaryZh: "这个 MIT 开源模板让项目文档只保留现行设计，把决策理由写进实施改动的提交。习惯 squash merge 的团队可以先检查最终提交正文保留了哪些信息。"
tags: ["git", "architecture-decisions", "coding-agents"]
titleEn: "A Git template that records design decisions in the commits that implement them"
titleZh: "把设计决策的理由写进实施改动的 Git 提交"
type: "open-source"
version: "Repository README and MIT license verified 2026-11-29"
verified: "2026-11-29"
status: "current"
tested: false
project: "58ced762aaf189df8250c9207dc2e54ffd92c88ca7380af4eb9402a4077abbbc"
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2026-11-29T10:35:42+08:00"
sources: [{"title": "c-w-z/commit-decision-record", "url": "https://github.com/c-w-z/commit-decision-record"}]
---
<p lang="zh-CN">c-w-z 的 MIT 开源模板 commit-decision-record 把设计决策的理由放进实施改动的 Git 提交正文，项目文档只保留现行设计。按作者在 README 中的设计，编码 Agent 平时从文档读取当前规则。有人问起某条规则的来历时，模板里的 trace-decision Skill 可以沿着代码旁的设计章节链接追溯，也可以在没有链接时从相关代码行查找提交。</p>

<p lang="en">c-w-z’s MIT-licensed commit-decision-record template puts the reasoning behind a design decision in the body of the Git commit that implements it. Project docs describe the current design. As outlined in the author’s README, coding agents consult those docs for current rules. When someone asks why a rule exists, the template’s trace-decision skill can follow a link from the code to the design section or look up commits from the relevant lines when there’s no link.</p>

<p lang="zh-CN">模板给提交正文约定了五个字段。Why 记下为什么改，Rejected 记下舍弃的方案，Cost 记下代价，Evidence 记下依据，Supersedes 指向被取代的决策。如果团队习惯 squash merge，可以先看合并后的提交正文是否保留这些信息。理由要是只写在分支上的单条提交里，又没带进最终提交，仅查主分支历史就找不到它。这是文档研究，未运行模板。<a href="https://github.com/c-w-z/commit-decision-record">项目仓库</a></p>

<p lang="en">The template gives commit messages five fields to work with. Why explains the change, Rejected captures the alternatives that were set aside, Cost records the trade-offs, Evidence records what informed the choice, and Supersedes points to the decision it replaces. If your team squash-merges, check whether that information survives in the final commit message. If the reasoning lives in a branch commit and never makes it into the squash commit, searching the main branch’s history alone won’t recover it. This write-up is based on the docs. We haven’t run the template. <a href="https://github.com/c-w-z/commit-decision-record">Project repository</a></p>
