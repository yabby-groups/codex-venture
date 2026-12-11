---
category: "coding"
summaryEn: "RuleCheck repeats a task with and without repository instructions, giving teams a way to spot checkable rules that may need automated enforcement."
summaryZh: "RuleCheck 在有无仓库指令的条件下重复跑同一任务，帮团队找出值得加自动检查的约定。"
tags: ["rulecheck", "claude-code", "repository-instructions"]
titleEn: "Which repository rules change what Claude Code does?"
titleZh: "拿掉指令文件再跑一遍，看看 Claude Code 到底听了哪条"
type: "insights"
version: "Claude Code CLI 2.1.322"
verified: "2026-12-11"
status: "current"
tested: false
editorial: {"score": 81, "tier": "standard", "audience": "core"}
published: "2026-12-11T20:03:38+08:00"
sources: [{"title": "Show HN: RuleCheck – does Claude Code follow your Claude.md and AGENTS.md?", "url": "https://github.com/moelsaka01/rulecheck"}]
---
<p lang="zh-CN">假设团队要求改动某个模块时同时更新对应的测试文件。可以设计一个会改到该模块的小任务，再用文件差异检查测试文件有没有一起改。RuleCheck 的 README 描述的就是这类对照：让 Claude Code 在有和没有指令文件的两种条件下反复跑同一个小任务，分别报告每条可检查规则的遵守频率。一次恰好遵守，两边都可能发生。</p>

<p lang="en">Suppose your team expects changes to a module to come with an update to its test file. Give Claude Code a small task that touches the module, then check the diff to see whether the test file changed too. That’s the kind of comparison the RuleCheck README describes. It runs the same probe several times with and without the instruction file and reports how often the agent follows each checkable rule in each condition. A single compliant run could happen either way.</p>

<p lang="zh-CN">如果保留指令时还是经常漏改，这条约定就有了加自动检查的理由。按项目文档，RuleCheck 会为漏守的规则生成 Claude Code hook 和 CI 检查，并在写入前测试两者。上面的例子只能判定测试文件是否有改动，测试写得好不好仍需要人判断。项目要求 Python 3.12、Git 和已登录的 Claude Code CLI 2.1.322，并拒绝其他 CLI 版本。本文依据文档，未运行项目。<a href="https://github.com/moelsaka01/rulecheck">RuleCheck 项目仓库</a></p>

<p lang="en">If the agent still often skips the test file with the instructions in place, that gives the team a concrete reason to add an automated check. The project says RuleCheck generates a Claude Code hook and a CI check for missed rules and tests both before writing them out. The example can tell you whether the test file changed. Judging the quality of those tests still takes a person. RuleCheck requires Python 3.12, Git, and a signed-in Claude Code CLI at exactly version 2.1.322. This article is based on the documentation. We did not run the project. <a href="https://github.com/moelsaka01/rulecheck">RuleCheck repository</a></p>
