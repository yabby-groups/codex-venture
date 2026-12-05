---
category: "coding"
summaryEn: "Ekamyth’s paired SWE-bench run shows where to look when testing cheaper model routing. Compare provider charges, passed tasks, and the cost of recovering failures."
summaryZh: "Ekamyth 在同一批编码题上对比了两种跑法。评估便宜模型时，可以把实付账单、逐题通过数和失败后的补救成本放在一起看。"
tags: ["claude-code", "swe-bench-verified", "model-routing"]
titleEn: "Claude Code routing cut the bill 45% and solved five fewer tasks"
titleZh: "给 Claude Code 加模型路由，账单少了 45%，也少过了 5 道题"
type: "stories"
version: "100 paired SWE-bench Verified tasks, report dated 2026-12-04"
verified: "2026-12-06"
status: "current"
tested: false
editorial: {"score": 86, "tier": "featured", "audience": "core"}
published: "2026-12-06T00:02:11+08:00"
sources: [{"title": "Claude Code with Agent OS: 1.7× verified fixes per dollar on SWE-bench Verified", "url": "https://ekamyth.ai/blog/claude-code-on-swe-bench-with-agent-os"}]
---
<p lang="zh-CN">同样的 100 道题，Claude Code 直接跑通过了 98 道，经 Ekamyth Agent OS 路由后通过了 93 道。模型供应商账单从 30.15 美元降到 16.45 美元。Anupam Pandey 在 2026 年 12 月 4 日发布的厂商报告中写道，两组使用相同的起始模型，由 SWE-bench Verified 的官方程序评分。<a href="https://ekamyth.ai/blog/claude-code-on-swe-bench-with-agent-os">原始报告</a></p>

<p lang="en">Plain Claude Code solved 98 of the same 100 tasks that Claude Code with Ekamyth Agent OS solved 93 of. The provider bill dropped from $30.15 to $16.45. In Ekamyth’s December 4, 2026 report, Anupam Pandey says both runs started with the same model and used the official SWE-bench Verified grader. <a href="https://ekamyth.ai/blog/claude-code-on-swe-bench-with-agent-os">Original report</a></p>

<p lang="zh-CN">逐题对照后，93 道两组都通过，2 道两组都失败，剩下 5 道只有直接跑的那组通过。Pandey 报告称，差异按预注册检验未达统计显著。对这批题而言，经路由后每美元通过的题数约为原来的 1.7 倍。报告所说的最高 82% 降幅来自部分工作交给 Sonnet 5.5 的 41 道题。报告列有逐题结果和预注册方案，本站未复跑。</p>

<p lang="en">The paired results show 93 tasks both runs solved and two neither solved. Plain Claude Code alone solved the other five. Pandey reports that the difference fell short of statistical significance under the preregistered test. Across the full set, routing yielded about 1.7 times as many verified fixes per dollar. The reported savings of up to 82% came from the 41 tasks routed partly to Sonnet 5.5. The report points to the per-task results and preregistered plan. We did not rerun the benchmark.</p>

<p lang="zh-CN">如果你也想按任务换模型，可以先挑一批有自动验收、返工代价低的工单，用两种配置各跑一遍。除了账单和通过数，还要记录便宜方案失败后，换回原模型重跑或交给人处理要花多少。报告中的 13.70 美元是模型供应商账单的差额，团队能省下多少还要看自己的补救成本。</p>

<p lang="en">If you’re considering model routing, start with tickets that have automated acceptance checks and are cheap to retry. Run the same tickets under both configurations. Alongside the bill and pass count, track what it costs to rerun a failed task with the original model or hand it to a person. The $13.70 gap in this study is the difference in provider charges. Your net savings depend on what recovery costs.</p>
