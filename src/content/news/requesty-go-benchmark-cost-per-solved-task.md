---
category: "coding"
summaryEn: "Requesty reports that DeepSeek V4.1 Flash 1214 solved 113 of 129 tasks from its Go backend at about $0.13 per solved task. The result offers a cost reference with a clear single-codebase limit."
summaryZh: "Requesty 报告称，DeepSeek V4.1 Flash 1214 在其 Go 后端测试中解决了 129 道任务中的 113 道，每道解决任务约花费 0.13 美元。这是一个有单一代码库边界的成本参照。"
tags: ["deepseek", "coding-benchmarks", "api-pricing", "go"]
titleEn: "What a solved coding task costs in Requesty’s Go benchmark"
titleZh: "解决一道编码任务花多少钱？Requesty 给出一组 Go 后端数据"
type: "insights"
version: "DeepSeek V4.1 Flash 1214; Requesty benchmark, December 2026"
verified: "2026-12-17"
status: "current"
tested: false
editorial: {"score": 72, "tier": "standard", "audience": "core"}
published: "2026-12-17T20:07:23+08:00"
sources: [{"title": "New DeepSeek Flash beats Sonnet 5.5 and GPT-6 Astra on our coding benchmark", "url": "https://www.requesty.ai/blog/deepseek-v4-1-flash-1214-coding-benchmark"}]
---
<p lang="zh-CN">Requesty 的一组 Go 后端测试给按量付费的开发者提供了一个成本参照：该公司报告称，DeepSeek V4.1 Flash 1214 在 129 道任务中解决了 113 道，整轮花费 14.86 美元，平均每道解决的任务约 0.13 美元。这个数字把整轮费用除以成功数，因此未解决任务的开销也计入了平均值。</p>

<p lang="en">A set of Go backend tests from Requesty offers a cost reference for developers paying by usage. The company reports that DeepSeek V4.1 Flash 1214 solved 113 of 129 tasks for a total of $14.86, or about $0.13 per solved task. Dividing the full run cost by the number solved also includes spending on tasks the model did not solve.</p>

<p lang="zh-CN">作者 Thibault Jaigu 称，这些任务来自 Requesty 自己的路由、计费、供应商适配器和分析代码。模型拿到变更前的代码库和功能描述；只有新增变更对应的隐藏测试以及原有测试全部通过，才算解决。按这套标准，1214 的解决率为 87.6%，在 36 个模型中并列第四；与在相同任务、测试框架和机器上运行的 1017 版本相比，高出约 15 个百分点。</p>

<p lang="en">Author Thibault Jaigu says the tasks came from Requesty’s own router, billing, provider adapter, and analytics code. Each model received the repository as it stood before a change, plus a description of what to build. A task counted as solved only if both hidden tests for the change and existing tests passed. On that measure, 1214 scored 87.6%, tied for fourth among 36 models and about 15 percentage points above the 1017 version run on the same tasks, harness, and machine.</p>

<p lang="zh-CN">这个结果适合用来提出选型问题，还不足以预测另一家团队的账单：任务都来自同一个 Go 后端，测试也只能衡量其覆盖到的行为。比较自己的候选模型时，可以同时记录解决率、整轮费用和每道解决任务成本，并留意实际计费与任务类型；这组报告不能证明其他工作流会得到相同排序或成本优势。</p>

<p lang="en">The result is a useful starting point for model selection, but it cannot predict another team’s bill. The tasks all come from one Go backend, and the tests measure only the behavior they cover. Teams comparing models can record solve rate, total run cost, and cost per solved task together, while checking their own billing conditions and task mix. This report does not establish the same ranking or cost advantage for other workflows.</p>
