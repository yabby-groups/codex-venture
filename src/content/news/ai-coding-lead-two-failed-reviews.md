---
category: "coding"
summaryEn: "Feng Jiachun describes how he divided a distributed storage feature across coding agents and when he took a change back from the review loop."
summaryZh: "一个分布式存储功能拆成 30 项工作，作者记录已有 22 项合并。他把设计拍板和两次审查不过后的处置留给了人。"
tags: ["coding-agents", "code-review", "parallel-work"]
titleEn: "On this coding-agent team, two failed reviews bring in a human"
titleZh: "并行交给编码 Agent 的改动，两次审查不过就交回给人"
type: "stories"
version: "Original account published 2026-11-27"
verified: "2026-12-06"
status: "current"
tested: false
editorial: {"score": 86, "tier": "featured", "audience": "core"}
published: "2026-12-06T16:03:44+08:00"
sources: [{"title": "One Tech Lead, Many Workers: My AI Coding Workflow", "url": "https://fengjiachun.github.io/posts/tech-lead-ai-workflow"}]
---
<p lang="zh-CN">同一份改动连续两次过不了本地审查，就交回给人。11 月 27 日，Feng Jiachun 在个人博客上记录了这条规则。他把一个分布式存储功能拆成多项工作，由一个持续运行的编码会话负责设计文档、分派任务和维护跟踪议题。遇到设计选择，这个会话把选项和推荐方案交给他，由他拍板。</p>

<p lang="en">When a change fails local review twice, a human steps in. Feng Jiachun described that rule in a November 27 post about splitting a distributed storage feature across coding sessions. One long-running lead session handled the design document, delegated work, and maintained the tracking issue. For design decisions, it presented options and a recommendation. Feng made the call.</p>

<p lang="zh-CN">每个执行会话负责一项任务。通常在推送之前，review-bridge 会把代码差异和书面要求交给另一家供应商的模型审查。通过本地检查并获得负责人会话批准后，执行会话才推送分支、开草稿 PR。两次未过时，Feng 可以直接批准推送。对队友审查意见所需的少量、不改变行为的修改，负责人会话审过后也可以跳过本地检查。</p>

<p lang="en">Each worker session took one task. Before a normal push, review-bridge sent the diff and written requirements to a model from another provider. Once the diff passed that check and the lead session approved it, the worker pushed its branch and opened a draft PR. After two failed checks, Feng could approve a push himself. Small changes requested by teammates could also skip the local check with the lead session’s approval if they left behavior unchanged.</p>

<p lang="zh-CN">文章发布时，Feng 报告跟踪议题上的 30 项工作已有 22 项合并，最多同时有 5 个 PR 在审。这是单个功能的作者记录，可用来了解当时的并行规模。即使只有几个会话，也可以沿用这套分工里最具体的两项约定：动手前写明验收条件，两次退回后由指定的人接手。</p>

<p lang="en">At publication, Feng reported that 22 of the 30 tracked items had merged and that as many as five PRs were in review at once. Those figures describe the scale of one feature in the author’s account. A setup with just a few sessions can still borrow two concrete rules from it. Write down the acceptance criteria before work begins, and name the person who takes over after the second failed review.</p>
