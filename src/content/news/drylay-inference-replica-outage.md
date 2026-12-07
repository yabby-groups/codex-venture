---
category: "open-source"
summaryEn: "Drylay shares one JSON topology and simulation engine between its browser editor and CLI, giving inference teams a way to compare queue behavior before and after losing a replica."
summaryZh: "Drylay 的浏览器编辑器和命令行共用一份 JSON 拓扑和同一个模拟引擎，可以比较推理副本下线前后的排队情况。"
tags: ["inference", "simulation", "capacity-planning"]
titleEn: "Drylay models what happens when an inference replica goes offline"
titleZh: "少一个推理副本会排多长的队？Drylay 可以先模拟"
type: "open-source"
version: "Repository README verified 2026-12-07"
verified: "2026-12-08"
status: "current"
tested: false
project: "c810781b83466024572b9ac70ee3a59cfa3ae41534437aeef130233ac9220b75"
editorial: {"score": 69, "tier": "standard", "audience": "vertical"}
published: "2026-12-08T00:00:41+08:00"
sources: [{"title": "sernote/drylay", "url": "https://github.com/sernote/drylay"}]
---
<p lang="zh-CN">三个推理副本下线一个，请求会积压到什么程度？Sergey Notevskiy 的 Drylay 用一份 JSON 描述服务拓扑，浏览器里的编辑界面和命令行共用同一个模拟引擎。项目 README 展示了路由器向三个 LLM 副本分发请求、其中一个副本下线的场景。</p>

<p lang="en">How much would requests back up if one of three inference replicas went offline? Sergey Notevskiy’s Drylay describes the service topology in a single JSON file and uses the same simulation engine in the browser editor and command-line interface. The README shows a router sending requests to three LLM replicas as one goes offline.</p>

<p lang="zh-CN">可以保留同一份拓扑和流量假设，只改变一个副本的可用状态，再比较队列、延迟和成本。如果模拟里少一个副本就出现明显积压，实际压测可以先核对剩余副本在相同流量下能处理多少请求。这里依据项目文档描述用法，模拟结果取决于输入参数。<a href="https://github.com/sernote/drylay">Drylay 项目</a></p>

<p lang="en">Keep the topology and traffic assumptions fixed, change the availability of one replica and compare queues, latency and spend. If the simulation shows a sharp backlog, the first thing to check in a real load test is how much traffic the remaining replicas can serve at that load. This use case comes from the project documentation, and the simulation results depend on the supplied parameters. <a href="https://github.com/sernote/drylay">Drylay project</a></p>
