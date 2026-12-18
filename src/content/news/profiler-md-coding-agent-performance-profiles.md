---
category: "coding"
summaryEn: "Tomer Aberbach’s profiler-md turns a Node CPU profile into Markdown that a coding agent can use to investigate hotspots."
summaryZh: "profiler-md 把 Node CPU profile 转成 Markdown，让编码 Agent 有热点数据可查，而不只是猜测瓶颈。"
tags: ["performance", "node-js", "coding-agents"]
titleEn: "Give a coding agent a Node CPU profile it can read"
titleZh: "让编码 Agent 读懂 Node 的 CPU 性能剖析结果"
type: "insights"
version: "项目资料截至 2026-12-18"
verified: "2026-12-19"
status: "current"
tested: false
editorial: {"score": 76, "tier": "standard", "audience": "core"}
published: "2026-12-19T04:05:15+08:00"
sources: [{"title": "Show HN: profiler-md – Let your coding agent read performance profiles", "url": "https://github.com/TomerAberbach/profiler-md"}]
---
<p lang="zh-CN">让编码 Agent 排查 Node 程序性能时，先给它一份剖析结果，比只让它读代码猜瓶颈更有调查方向。Tomer Aberbach 的 <a href="https://github.com/TomerAberbach/profiler-md">profiler-md</a> 将性能剖析数据转成 Markdown；作者展示的 Node CPU profile 输出包含函数自身耗时、样本数、调用树和调用关系。</p>

<p lang="en">When asking a coding agent to investigate a slow Node program, a performance profile gives it evidence to work from instead of source code alone. Tomer Aberbach’s <a href="https://github.com/TomerAberbach/profiler-md">profiler-md</a> converts profiling data into Markdown. His Node CPU profile example includes time spent in individual functions, sample counts, a call tree, and caller and callee breakdowns.</p>

<p lang="zh-CN">作者给出的路径是先用 <code>node --cpu-prof script.js</code> 运行脚本，再用 <code>npx profiler-md CPU.*.cpuprofile</code> 转换生成的 profile，把结果交给 Agent。热点样本适合指引下一步调查，但它们本身不能证明一次代码修改带来了加速；作者也提到，单次前后运行时间容易受到噪声影响。这里依据项目资料介绍，未实际运行该工具。</p>

<p lang="en">The author’s example runs the script with <code>node --cpu-prof script.js</code>, then converts the generated profile with <code>npx profiler-md CPU.*.cpuprofile</code> for an agent to read. Hot samples can guide the next investigation, but they do not by themselves prove that a change made the program faster; Aberbach also notes that a single before-and-after timing can be noisy. This account is based on the project’s materials; we did not run the tool.</p>
