---
category: "agents"
summaryEn: "A documentation workflow study found that cheap routers can trigger extra calls to expensive generators. A specialist router cut reference cost by about half on the first task."
summaryZh: "文档工作流实验发现，便宜的路由模型可能多叫几次昂贵的生成模型。专用模型接管完整路由后，首项任务的参考成本约减半。"
tags: ["agent-routing", "documentation", "evaluation"]
titleEn: "A cheaper agent router can trigger more expensive calls"
titleZh: "Agent 路由换便宜了，昂贵的生成调用可能反而变多"
editorial: {"score": 85, "tier": "featured", "audience": "core"}
published: "2026-11-29T04:15:42+08:00"
sources: [{"title": "The Control-Flow Tax: Specialized Decision Routing for LLM Agent Workflows", "url": "https://arxiv.org/abs/2611.32365"}]
---
<p lang="zh-CN">一项软件文档生成实验里，首项任务有 42.5% 的基线参考成本花在决定下一步怎么走。预印本作者报告，便宜的通用路由模型可能额外调用昂贵的生成模型。让专用模型 Jev 接管全部有限动作的路由、由 Sol 生成文档后，首项任务的平均参考成本下降 49.6%，平均耗时下降 33.2%。只让 Jev 接管存在性判断，成本降幅为 1.8%。<a href="https://arxiv.org/abs/2611.32365">arXiv 预印本</a></p>

<p lang="en">In a software documentation experiment, deciding what to do next accounted for 42.5% of the baseline reference cost on the first task. The preprint authors report that cheap general-purpose routers can trigger extra calls to the expensive generator. With a specialist model, Jev, handling all routing among a fixed set of actions and Sol writing the documents, mean reference cost fell by 49.6% and mean elapsed time by 33.2% on that task. Assigning Jev only the existence check cut cost by 1.8%. <a href="https://arxiv.org/abs/2611.32365">arXiv preprint</a></p>

<p lang="zh-CN">四项任务共纳入 480 次有效运行，其中 470 次完成，10 次触及请求上限。其余三项里，完整专用路由的参考成本降幅为 40.5% 至 42.9%。如果你也要换文档工作流里的路由模型，可以在同一批任务上记录路由成本、生成模型调用次数、完成率和总耗时。把失败运行的开销也计入，再按完成数核算单件成本。</p>

<p lang="en">Across four tasks, 470 of 480 valid runs completed and 10 hit the request limit. On the other three tasks, full specialist routing cut reference cost by 40.5% to 42.9%. If you’re swapping routers in a documentation workflow, track routing cost, generator calls, completion rate, and elapsed time on the same set of tasks. Include the cost of failed runs when calculating cost per completed task.</p>
