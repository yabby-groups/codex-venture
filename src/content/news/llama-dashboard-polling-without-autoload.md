---
category: "open-source"
summaryEn: "The terminal dashboard tracks prompt processing and generation separately. Its polls leave model residency alone, while the u key explicitly unloads a llama-server model."
summaryZh: "这个终端面板分开显示提示词处理和回答生成的吞吐。轮询不会触发模型加载，但按 u 会主动卸载选中的 llama-server 模型。"
tags: ["local-inference", "llama-server", "monitoring"]
titleEn: "llama-dashboard polls llama-server without loading models"
titleZh: "llama-dashboard 查询 llama-server 时不触发模型加载"
editorial: {"score": 81, "tier": "standard", "audience": "core"}
published: "2026-12-08T02:00:37+08:00"
sources: [{"title": "junkdog/llama-dashboard", "url": "https://github.com/junkdog/llama-dashboard"}]
---
<p lang="zh-CN">如果 llama-server 一次只允许驻留一个模型，监控轮询也得避免触发模型加载。llama-dashboard 的 README 说明，它查询每个模型时都会发出带 <code>autoload=false</code> 的 GET 请求。这样，查询未驻留的模型就不会触发加载，也就不会把正在使用的模型挤出去。</p>

<p lang="en">When llama-server is configured to keep only one model resident, even a monitoring poll needs to avoid triggering a model load. The llama-dashboard README says the terminal dashboard sends each per-model GET request with <code>autoload=false</code>. Polling a model that isn't loaded therefore won't load it and displace the one already in use.</p>

<p lang="zh-CN">面板支持监控一个或多个 llama-server 调度实例，也可以同时查看 AMD 的 loom-serve。它把提示词处理吞吐（prefill）和回答生成吞吐（decode）分开显示，方便区分输入处理慢和出字慢。按 <code>u</code> 会主动卸载选中的 llama-server 模型，这是项目文档列出的唯一写操作。这些行为来自仓库说明，尚未实测。<a href="https://github.com/junkdog/llama-dashboard">项目仓库</a></p>

<p lang="en">The dashboard can monitor one or more llama-server dispatchers alongside AMD's loom-serve. It shows prompt-processing throughput (prefill) separately from generation throughput (decode), so you can distinguish slow input processing from slow output. Pressing <code>u</code> unloads the selected llama-server model, the only write action documented by the project. These behaviors are documented in the repository and were not tested for this article. <a href="https://github.com/junkdog/llama-dashboard">Project repository</a></p>
