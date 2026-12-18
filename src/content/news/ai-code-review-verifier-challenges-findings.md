---
category: "coding"
summaryEn: "An early self-hosted PR reviewer describes a separate verification step, a cost cap and memory for dismissed findings. Its published cost example is a demo."
summaryZh: "一个早期自托管 PR 审查工具提出用独立模型反驳疑点，并设置成本上限、记录已否决意见；公开成本示例来自演示。"
tags: ["code-review", "agents", "github", "bitbucket"]
titleEn: "This PR reviewer asks another model to challenge its findings"
titleZh: "这个 PR 审查工具让另一个模型反驳审查意见"
type: "insights"
version: "v3 early release"
verified: "2026-12-18"
status: "current"
tested: false
editorial: {"score": 78, "tier": "standard", "audience": "core"}
published: "2026-12-18T16:09:50+08:00"
sources: [{"title": "Show HN: AI Code Review – open-source PR reviewer where a verifier argues back", "url": "https://hemanth1999k.github.io/ai-code-review"}]
---
<p lang="zh-CN">一条 AI 审查意见发到拉取请求之前，能否先让另一个模型试着推翻它？<a href="https://hemanth1999k.github.io/ai-code-review">AI Code Review 的项目页面</a>介绍了这种做法：安全、正确性、可靠性和代码膨胀四类专门审查并行进行，随后由验证模型反驳严重发现，被推翻的意见会被丢弃。</p>

<p lang="en">Before an AI review finding reaches a pull request, could another model try to prove it wrong? The <a href="https://hemanth1999k.github.io/ai-code-review">AI Code Review project page</a> describes that approach: four specialists review security, correctness, reliability and bloat in parallel, then a verifier challenges serious findings and discards those it refutes.</p>

<p lang="zh-CN">项目称，它可自行托管，支持 GitHub 和 Bitbucket；用户可以在 PR 中评论 <code>/ai-review</code> 发起审查。较大的 PR 会先经过任务分配，并估算最坏情况下的成本，超过设定上限则拒绝运行。页面还描述了团队记忆，用来过滤团队已经否决的意见。项目处于早期发布阶段；页面引用的 0.31 美元成本来自一个故意植入安全漏洞的演示 PR，不能用来推断生产环境的成本或效果。以上为项目方的设计说明，编辑部未运行验证。</p>

<p lang="en">The project says it can be self-hosted and supports GitHub and Bitbucket, with reviews requested by commenting <code>/ai-review</code> on a PR. For larger PRs, a triage step assigns work and estimates worst-case cost; a review is refused if the estimate exceeds the configured cap. The page also describes team memory that filters findings the team has already dismissed. This is an early release: the page’s $0.31 example comes from a demo PR with deliberately introduced security bugs, so it does not establish production cost or effectiveness. These are the project’s design claims; we have not run the tool.</p>
