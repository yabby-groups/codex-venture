---
category: "agents"
summaryEn: "jbot’s repository checklist turns a reported CI failure into a procedure you can adapt. Search both names, trace the simulator and test configuration, and migrate deployed variables separately."
summaryZh: "jbot 记录了一次 CI 模拟器继续读取旧变量的故障。它的仓库清单可以借来用：同时查新旧键名，核对模拟器和测试配置，再单独迁移部署变量。"
tags: ["configuration", "ci", "coding-agents"]
titleEn: "Renaming an environment variable? Check what CI actually reads"
titleZh: "改环境变量名时，查一遍 CI 真正读的配置"
type: "workflows"
version: "jbot add-config-key document reviewed 2026-12-08"
verified: "2026-12-09"
status: "current"
tested: false
editorial: {"score": 83, "tier": "standard", "audience": "core"}
published: "2026-12-09T08:11:49+08:00"
sources: [{"title": "add-config-key", "url": "https://github.com/blakefren/jbot/blob/main/.agents/skills/add-config-key/SKILL.md"}]
---
<p lang="zh-CN">jbot 的 <code>add-config-key</code> 文档记了一次配置改名漏项。CI 用的模拟器还在读 <code>JBOT_REST_BONUS_PER_DAY</code>，导致新配置 <code>JBOT_REST_MULTIPLIER</code> 在模拟时被忽略。12 月 5 日收录的这份仓库文档，把模拟脚本和应用代码都列入了改名检查范围。<a href="https://github.com/blakefren/jbot/blob/main/.agents/skills/add-config-key/SKILL.md">jbot 的检查清单</a></p>

<p lang="en">The jbot repository’s <code>add-config-key</code> document records a missed reference during a configuration rename. The CI simulator still read <code>JBOT_REST_BONUS_PER_DAY</code>, so it ignored the new <code>JBOT_REST_MULTIPLIER</code> setting. The checklist, recorded on December 5, 2026, puts the simulation script and application code on the same list of places to review. <a href="https://github.com/blakefren/jbot/blob/main/.agents/skills/add-config-key/SKILL.md">jbot’s checklist</a></p>

<p lang="zh-CN">给自己的仓库写类似说明时，可以要求 Agent 同时搜新旧键名，并点名 CI 实际调用的脚本和测试构造配置的入口。jbot 点名了 <code>scripts/simulate_powerups.py</code> 和测试辅助函数 <code>make_config()</code>，还要求核对 <code>.env.template</code> 和文档。把这些路径写进说明，下次改名就有一份具体的核对清单。</p>

<p lang="en">For your own repository, tell the agent to search for both names and identify the scripts CI actually runs and the helpers that build test configuration. jbot names <code>scripts/simulate_powerups.py</code> and the <code>make_config()</code> test helper, alongside <code>.env.template</code> and the docs. Recording the equivalent paths gives the agent a concrete checklist for the next rename.</p>

<p lang="zh-CN">清单还应提醒维护者迁移现有配置。按 jbot 文档的说明，更新仓库里的模板后，已有的 <code>.env</code> 和 Railway 环境变量仍需单独更新。上述故障来自项目文档的记述，本文未运行对应的 CI 模拟。</p>

<p lang="en">Include a reminder to migrate existing settings. As jbot’s document points out, existing <code>.env</code> files and Railway variables still need separate updates after the repository template changes. The incident comes from the project’s account, and Codex Venture did not rerun the CI simulation.</p>
