---
category: "agents"
summaryEn: "Across 880 pull requests in two Python repositories, a review process rejected proposals that cited nonexistent evidence. The study found no improvement on held-out tasks after ten retrospectives."
summaryZh: "一项覆盖两个 Python 仓库、880 个 PR 的研究发现，规则审核能拦下引用不存在证据的提案。十轮复盘后，留出任务的表现仍未改善。"
tags: ["coding-agents", "pull-requests", "evaluation"]
titleEn: "A coding agent pipeline approved 55 rule changes and saw no improvement on held-out tasks"
titleZh: "编程 Agent 流程批准了 55 项规则提案，留出任务表现未改善"
editorial: {"score": 87, "tier": "featured", "audience": "core"}
published: "2026-11-29T15:33:00+08:00"
sources: [{"title": "Admitted Is Not Effective: Lessons from a Notary-Gated Retrospective Loop in an Agentic Pipeline", "url": "https://arxiv.org/abs/2611.29727"}]
---
<p lang="zh-CN">一项预注册研究让四阶段编程 Agent 流程每处理 10 个 PR 就复盘一次，由一个 Agent 提议修改长期规则，再由审核环节决定采纳、合并或驳回，并记录每项决定。研究覆盖两个 Python 仓库的 880 个 PR。89 项提案中有 55 项获准，另有 8 项因引用不存在的证据被驳回。经过十轮复盘，作者在留出任务的评审评论和隐藏测试通过情况上均未观察到改善。<a href="https://arxiv.org/abs/2611.29727">arXiv 预印本</a></p>

<p lang="en">In a preregistered study, a four-stage coding agent pipeline ran a retrospective every 10 pull requests. One agent proposed changes to standing rules, and a reviewer recorded whether each proposal was accepted, merged, or rejected. Across 880 pull requests in two Python repositories, 55 of 89 proposals were accepted and eight were rejected for citing nonexistent evidence. After ten retrospectives, the authors observed no improvement on held-out tasks in either review comments or hidden-test outcomes. <a href="https://arxiv.org/abs/2611.29727">arXiv preprint</a></p>

<p lang="zh-CN">实验中，每个 PR 平均只有 0.45 条评审评论，能用来发现重复问题的反馈很少。维护 AGENTS.md 的团队可以给每条拟添加的规则记两笔：它针对哪个反复出现的问题，以及哪项未参与规则制定的任务能检验效果。前一项帮助审查规则的来由，后一项为日后保留或删除规则提供依据。</p>

<p lang="en">The study averaged 0.45 review comments per pull request, leaving little feedback from which to identify recurring problems. Teams maintaining an AGENTS.md file can record two things for each proposed rule: the recurring problem it addresses and a fresh task that can test whether it helps. The first gives reviewers a way to check why the rule was proposed. The second helps them decide whether to keep or retire it.</p>
