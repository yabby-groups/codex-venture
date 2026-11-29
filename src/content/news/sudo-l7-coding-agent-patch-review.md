---
category: "coding"
summaryEn: "The benchmark turns three judgment calls into questions for your next PR review: did the agent challenge the ticket’s assumptions, look for reusable code, and report what it checked?"
summaryZh: "这项基准给 Agent 的 PR 审查补了三个问题：有没有质疑工单前提、查找可复用实现，并交代实际验证的范围？"
tags: ["coding-agents", "benchmarks", "code-review"]
titleEn: "sudo L7 tests what a green check misses in coding-agent patches"
titleZh: "Agent 补丁通过了测试，sudo L7 还会查什么？"
editorial: {"score": 86, "tier": "featured", "audience": "core"}
published: "2026-11-29T23:01:58+08:00"
sources: [{"title": "sudo L7: Can Coding Agents Act Like Staff Engineers?", "url": "https://arxiv.org/abs/2611.30517"}]
---
<p lang="zh-CN">sudo L7 的判分规则给审查编程 Agent 补丁的开发者提了个醒。一次尝试必须满足严重度最高两级的全部标准才算通过，而这些必过项中，超过一半考查的是功能正确性之外的表现。评审会读取 Agent 的交互记录、检查并运行代码，把测试输出作为证据之一。</p>

<p lang="en">The sudo L7 scoring rules offer a reminder for developers reviewing coding-agent patches. An attempt passes only if it meets every criterion in the two highest severity tiers, and more than half of those requirements assess something beyond functional correctness. The grader reads the agent transcript, inspects and runs the code, and uses test output as one source of evidence.</p>

<p lang="zh-CN">审查含糊工单对应的 PR 时，可以追问三件事。Agent 有没有指出工单中可疑的前提？有没有找到可以复用的现有实现？有没有说清哪些路径实际验证过、哪些还没检查？论文作者从前沿模型曾经失败的场景中选出 60 道任务，多数来自私有生产代码库。榜单通过率反映的是这组特意挑选的难例，适用范围也限于这组任务。<a href="https://arxiv.org/abs/2611.30517">arXiv 预印本</a></p>

<p lang="en">For a PR that starts from a vague ticket, ask three questions. Did the agent flag a questionable assumption? Did it find existing code it could reuse? Did it explain which paths it actually verified and which it left unchecked? The authors selected 60 tasks from situations where frontier models had previously failed, mostly in private production codebases. The leaderboard pass rates apply to this deliberately challenging set. <a href="https://arxiv.org/abs/2611.30517">arXiv preprint</a></p>
