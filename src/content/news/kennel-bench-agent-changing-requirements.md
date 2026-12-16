---
category: "coding"
summaryEn: "Kennel Bench asks coding agents to maintain a dog daycare API through 18 specifications, tracking time and resources as well as test results."
summaryZh: "Kennel Bench 让编码 Agent 随 18 个规格版本维护狗舍 API，同时记录测试结果、时间和资源消耗。"
tags: ["coding-agents", "benchmarks", "openapi"]
titleEn: "A coding-agent benchmark built around changing requirements"
titleZh: "让编码 Agent 追着需求变：一个关注迭代成本的基准"
type: "insights"
version: "Benchmark v1.0.1-29-gcbf9f5a"
verified: "2026-12-16"
status: "current"
tested: false
editorial: {"score": 71, "tier": "standard", "audience": "core"}
published: "2026-12-16T20:06:43+08:00"
sources: [{"title": "Show HN: Kennelbench – Which language is the most token-efficient for CRUD apps?", "url": "https://www.kennelbench.pet/"}, {"title": "Targeted research", "url": "https://github.com/baalimago/kennelbench"}]
---
<p lang="zh-CN">一个狗舍登记 API 刚做完，客户就要求检查疫苗、增加分页，还改变了列表响应格式。Kennel Bench 把这样的连续变更做成编码 Agent 基准：Agent 从第一份 OpenAPI 规格开始实现服务，再依次适配共 18 个版本，每轮都由隐藏测试检查。</p>

<p lang="en">A dog daycare registry has barely shipped when the customer asks for vaccination checks and pagination, changing the list response format along the way. Kennel Bench turns that sequence into a coding-agent benchmark: an agent implements a service from an initial OpenAPI specification, then adapts it through 18 versions, with hidden tests checking each stage.</p>

<p lang="zh-CN"><a href="https://github.com/baalimago/kennelbench">项目文档</a>称，基准会记录 token、墙钟时间和 CPU、内存及磁盘资源；从 1.1.0 起还加入负载测试，服务在负载下超时就无法通过该版本。重复运行后，报告会比较均值和离散程度。这让读者可以把反复修改与等待时间放进评估，而不只看第一次生成是否成功。</p>

<p lang="en">The <a href="https://github.com/baalimago/kennelbench">project documentation</a> says the benchmark records tokens, wall-clock time, and CPU, memory, and disk resources. A load test starts at version 1.1.0; a service that times out under load fails that version. Repeated runs can be compared by their mean and spread. The design makes room to assess repeated changes and waiting time alongside whether the first implementation succeeds.</p>

<p lang="zh-CN">这里介绍的是基准设计，并非语言排名的独立验证。现有材料没有提供足以核对各语言结论的逐轮结果、模型与 harness 配置或失败统计；它也只覆盖这个持续演进的狗舍 API 场景。编辑部未运行该基准。</p>

<p lang="en">This describes the benchmark’s design, not an independently verified language ranking. The supplied material does not include enough per-stage results, model and harness configurations, or failure statistics to check its language comparisons. The scenario is also limited to one evolving dog daycare API. We have not run the benchmark.</p>
