---
category: "coding"
summaryEn: "EvalDiff’s 30-case demo shows why a higher mean score can conceal regressions, and where its free browser preview stops."
summaryZh: "EvalDiff 的 30 案例演示说明平均分上升也可能藏着退步，以及免费浏览器预览的检查边界。"
tags: ["llm-evaluation", "jsonl", "evaldiff"]
titleEn: "A higher average can hide five regressions: an EvalDiff demo"
titleZh: "平均分涨了，五个案例却严重退步：EvalDiff 的演示"
type: "insights"
version: "公开演示页面，2026-12-21 核对"
verified: "2026-12-21"
status: "current"
tested: false
editorial: {"score": 71, "tier": "standard", "audience": "core"}
published: "2026-12-21T12:09:00+08:00"
sources: [{"title": "Show HN: EvalDiff – 100% local LLM eval JSONL diff and CI gate (no uploads)", "url": "https://evaldiff.miaodui.workers.dev/try"}]
---
<p lang="zh-CN">提示词更新后的平均分提高了 0.01，仍可能掩盖个别案例的严重退步。<a href="https://evaldiff.miaodui.workers.dev/try">EvalDiff 的公开演示</a>用 30 个案例说明这个问题：页面称其中五个严重退步，另有两个结果无法确定。这个例子适合提醒评审者在看平均分之外，也逐条检查输出。</p>

<p lang="en">A prompt update can raise the mean score by 0.01 while hiding serious regressions in individual cases. <a href="https://evaldiff.miaodui.workers.dev/try">EvalDiff’s public demo</a> illustrates the problem with 30 cases: the page reports five severe regressions and two inconclusive verdicts. It is a useful reminder to inspect individual outputs alongside the average.</p>

<p lang="zh-CN">演示页面提供基线和候选版本的 JSONL 文件对比，列出退步、改善、无法判定和缺失结果等筛选项。已有成对评测结果的开发者可以提供自己的文件进行浏览器本地对比；页面称兼容 Promptfoo、Langfuse、DeepEval、Arize Phoenix 和 OpenAI Evals 的数据。免费浏览器预览最多显示八行，因此不能据此检查完整文件；页面将完整报告列为付费功能。这些功能和兼容性来自项目页面描述，本文未运行验证。</p>

<p lang="en">The demo compares baseline and candidate JSONL files and offers filters for regressions, improvements, inconclusive verdicts, and missing results. Developers with paired evaluation results can supply their own files for a local browser comparison; the page lists compatibility with Promptfoo, Langfuse, DeepEval, Arize Phoenix, and OpenAI Evals. The free browser preview renders at most eight rows, so it cannot show the entire file; the page lists full reports as a paid feature. These capabilities and compatibility claims come from the project page and were not tested for this article.</p>
