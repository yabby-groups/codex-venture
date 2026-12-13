---
category: "coding"
summaryEn: "SkillUnit’s author reported API drift in six repositories with hand-written skills. The benchmark’s use of real compilers, runtimes, and CLIs suggests a check maintainers can apply to their own examples."
summaryZh: "SkillUnit 作者在六个带手写 Skill 的仓库里都发现了接口漂移。维护者可以从一条常用示例入手，在改 API 时用实际编译器或 CLI 验证。"
tags: ["skillunit", "agent-skills", "api-maintenance"]
titleEn: "When the API changes, run the examples your coding agent reads"
titleZh: "API 改了，把编码助手会照抄的 Skill 示例也跑一遍"
type: "stories"
version: "December 10, 2026 six-repository GPT-4.1 benchmark"
verified: "2026-12-13"
status: "current"
tested: false
editorial: {"score": 83, "tier": "standard", "audience": "core"}
published: "2026-12-13T16:04:36+08:00"
sources: [{"title": "We have a problem with agent skills describing APIs", "url": "https://skillunit.dev/benchmarks"}]
---
<p lang="zh-CN">如果 SDK 的 API 改了，而 <code>SKILL.md</code> 还在教编码助手用旧接口，助手就可能照着过时的示例生成代码。SkillUnit 作者在六个自带手写 Skill 的 JavaScript 和 TypeScript 仓库里都报告发现了这类漂移。评测用仓库实际的编译器、运行时或命令行工具给生成结果判分。<a href="https://skillunit.dev/benchmarks">SkillUnit 评测记录</a></p>

<p lang="en">When an SDK changes but its <code>SKILL.md</code> still teaches the old API, a coding agent can generate code straight from a stale example. The author of SkillUnit reports finding drift in all six JavaScript and TypeScript repositories examined, each of which shipped a hand-written skill. The benchmark graded generated code or commands against the repositories’ actual compilers, runtimes, or CLIs. <a href="https://skillunit.dev/benchmarks">SkillUnit benchmark</a></p>

<p lang="zh-CN">在 12 月 10 日的 GPT-4.1 单轮评测里，每题每种条件跑三次。原本的文字版 Skill 通过了 71/144 次，SkillUnit 通过了 101/144 次。ifc-lite 的结果却反过来，文字版通过 15/24 次，SkillUnit 通过 12/24 次。总表包含两个先导仓库和四个由作者以外人员设计盲测的仓库，整项评测由 SkillUnit 作者运行。</p>

<p lang="en">In the December 10 single-turn GPT-4.1 evaluation, each task ran three times per condition. The prose skills passed 71 of 144 runs and SkillUnit passed 101. On ifc-lite, the prose skill passed 15 of 24 while SkillUnit passed 12. The aggregate combines two pilot repositories and four with independently designed blind evaluation suites. The SkillUnit author ran the benchmark.</p>

<p lang="zh-CN">维护自家 Skill 时，可以先挑一个助手经常照抄的调用。SDK 示例就拿仓库当前版本编译或运行，命令示例就交给实际 CLI 验证。把检查和这段示例一起维护，下次改接口时就能发现 Skill 还在教旧用法。</p>

<p lang="en">Start with one call your agent is likely to copy. Compile or run an SDK example against the current repository version, or check a command example with the actual CLI. Keep the check alongside the example so the next API change can surface stale instructions.</p>
