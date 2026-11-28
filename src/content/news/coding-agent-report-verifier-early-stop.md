---
category: "coding"
summaryEn: "On 2,015 coding-agent test responses, a verifier that stopped after deciding whether to flag an error matched full generation closely on alert F1. Two early-stop methods counted the same number of tokens and still incurred different service costs."
summaryZh: "在 2,015 条编码 Agent 测试回复上，核验器作出告警判断后即停止，F1 接近完整生成。两种早停方案的逻辑 token 数相同，服务开销仍有差距。"
tags: ["ci", "verification", "inference"]
titleEn: "A coding-agent report verifier can stop before locating the error"
titleZh: "只需判断是否告警时，编码 Agent 报告核验可以提前停止"
editorial: {"score": 86, "tier": "featured", "audience": "core"}
published: "2026-11-29T04:02:12+08:00"
sources: [{"title": "Reading Decisions Before Spans: Efficient Generative Verification", "url": "https://arxiv.org/abs/2611.32931"}]
---
<p lang="zh-CN">核对编码 Agent 的测试报告时，核验器在输出错误位置之前就已经决定要不要报错。《Reading Decisions Before Spans》预印本 v2 的作者在一个冻结的 20 亿参数核验器上预填了七个固定语法 token，仅让模型生成决定错误列表是否为空的那个 token。在 2,015 条编码 Agent 的 TEST 回复上，按发布的参考标注计算，这一方案的告警 F1 为 83.43，完整生成则为 83.41。</p>

<p lang="en">When checking a coding agent’s test report, the verifier decides whether to flag an error before it produces an error location. In v2 of the <em>Reading Decisions Before Spans</em> preprint, the authors prefilled seven fixed syntax tokens in a frozen 2B-parameter verifier and let the model generate just the token that determines whether the error list is empty. Across 2,015 coding-agent TEST responses, alert F1 against the released reference labels was 83.43, compared with 83.41 for full generation.</p>

<p lang="zh-CN">作者报告，预填方案在 eager 执行下的驻留服务开销比完整生成低 84.84%。两种提前停止方案计入的逻辑 token 总数相同，预填仍比逐个生成至分支的方案节省 31.98%。在默认编译执行下，后一个差距为 6.74%–26.73%，告警判定也有小幅变化。CI 可以先用告警筛查报告，再对需要排查的案例运行定位，并分别记录告警 F1、实际服务开销和定位质量。上述 F1 只衡量告警。</p>

<p lang="en">The authors report 84.84% lower resident service cost than full generation in eager execution. The two early-stop variants counted the same number of logical tokens, yet prefilling cut that cost by 31.98% compared with generating each token up to the branch. Under default compiled execution, that gap ranged from 6.74% to 26.73%, with small changes in alert decisions. A CI pipeline could screen reports first, request locations for cases that need investigation, and track alert F1, measured service cost, and localization quality separately. The reported F1 covers alerting only.</p>
