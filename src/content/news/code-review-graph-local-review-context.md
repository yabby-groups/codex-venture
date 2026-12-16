---
category: "open-source"
summaryEn: "A local code graph gives coding assistants another way to find review context, with an explicit caveat for small edits and a circular recall benchmark."
summaryZh: "本地代码图谱为编码助手提供另一种查找审查上下文的方式，但小改动可能不划算，召回率基准也存在循环论证。"
tags: ["code-review", "mcp", "knowledge-graph"]
titleEn: "A local code graph for reviews, with a caveat for small edits"
titleZh: "用本地代码图谱辅助审查，单文件小改动可能不划算"
type: "open-source"
version: "README verified 2026-12-16"
verified: "2026-12-17"
status: "current"
tested: false
project: "344d46b0f790a3ec4e82f84067fda068e6f48f068ee696aeb6b319035d95134e"
editorial: {"score": 70, "tier": "standard", "audience": "core"}
published: "2026-12-17T04:00:01+08:00"
sources: [{"title": "tirth8205/code-review-graph", "url": "https://github.com/tirth8205/code-review-graph"}]
---
<p lang="zh-CN">审查跨文件改动时，<a href="https://github.com/tirth8205/code-review-graph">code-review-graph</a> 提供了一种上下文组织方式：在本地建立代码知识图谱，再通过 MCP 把相关代码关系交给编码助手。MCP 是助手连接外部工具的协议；这里的用途是让助手查询图谱，而不是只依赖当前打开的文件。</p>

<p lang="en">For reviews that span files, <a href="https://github.com/tirth8205/code-review-graph">code-review-graph</a> offers a way to organize context: build a local code knowledge graph and make relevant relationships available to a coding assistant through MCP. MCP is a protocol for connecting assistants to external tools; here, it gives the assistant a graph to consult alongside the files already open.</p>

<p lang="zh-CN">项目作者也给出了取舍：对于很小的单文件修改，图谱上下文可能比直接读文件更费成本。README 还说明，其影响范围预测的“召回率 1.0”基准使用了与预测器相同的图谱边作为真值，因此不能当作独立验证的实际召回率。项目采用 MIT 许可；以上判断来自项目文档，尚无独立运行结果。</p>

<p lang="en">The author also identifies a tradeoff: for a small, single-file edit, graph context can cost more than reading the file directly. The README says the impact predictor’s “recall 1.0” benchmark uses the same graph edges as both ground truth and predictor, so the figure is not an independent measure of real-world recall. The project is MIT-licensed; these observations come from its documentation, not an independent run.</p>
