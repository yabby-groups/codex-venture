---
category: "open-source"
summaryEn: "The MIT-licensed project puts a fresh reviewer behind existing checks and sets a limit on review rounds before a person takes over."
summaryZh: "这个 MIT 开源项目把独立审查放在现有检查之后，并给审查轮数设上限，到点由人接手。"
tags: ["code-review", "coding-agents", "claude-code"]
titleEn: "Readback gives AI-written code a fresh review after CI passes"
titleZh: "CI 通过后，readback 让没看过实现过程的 AI 再审一遍"
editorial: {"score": 79, "tier": "standard", "audience": "core"}
published: "2026-11-29T12:35:04+08:00"
sources: [{"title": "smrafiz/readback", "url": "https://github.com/smrafiz/readback"}]
---
<p lang="zh-CN">测试、lint 和 CI 全部通过后，readback 才让一个没看过实现过程的 AI 审查者接手。按项目 README 的设计，审查者只读本次变更。文档小改和登录、支付等高风险改动可以用不同的审查力度，审查到两轮或三轮的上限后，交给负责合并的人决定。</p>

<p lang="en">Readback waits for tests, lint, and CI to pass before handing the change to an AI reviewer that hasn’t seen how it was implemented. The project’s README describes a read-only reviewer that sees only the change. A small documentation edit can get a lighter review than a change to login or payments. After a cap of two or three rounds, the person responsible for merging makes the call.</p>

<p lang="zh-CN">如果你已经有一套编码 Agent 工作流，可以先借用两个规则：通过现有检查后，再开一个独立上下文审 diff，并事先定好人工接手的轮数。readback 以 MIT 许可证发布，为 Claude Code 提供插件，也把其他 Agent 可借用的规则写在文档里。维护者列出的证据来自历史缺陷回放和同一团队的三个仓库，总成本节省尚未测量。<a href="https://github.com/smrafiz/readback">项目仓库</a></p>

<p lang="en">If you already use a coding agent, two rules can carry over to your workflow. Wait for existing checks to pass before reviewing the diff in a fresh context, and decide in advance how many rounds to allow before a person takes over. Readback is MIT-licensed, offers a Claude Code plugin, and documents rules that other agents can use. The maintainers cite replays of past bugs and data from three repositories on one team. Overall cost savings remain unmeasured. <a href="https://github.com/smrafiz/readback">Project repository</a></p>
