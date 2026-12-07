---
category: "agents"
summaryEn: "Marc Smith’s Python tool links agent runs to case reviews so teams can see which rejection reasons cost the most in human time and model spend."
summaryZh: "Marc Smith 的 Python 工具把 Agent 执行轨迹接到工单验收记录上，方便按拒绝原因比较返工时间和模型支出。"
tags: ["agents", "observability", "human-review"]
titleEn: "The agent finished. How much work did the reviewer inherit?"
titleZh: "Agent 跑完了，审核员还要返工多久？"
type: "open-source"
version: "Repository README verified 2026-12-07"
verified: "2026-12-08"
status: "current"
tested: false
project: "e80252fe3cdd93a101a1fd51fe0214270a869db39afe2dc06de109a9e1f66177"
editorial: {"score": 84, "tier": "standard", "audience": "core"}
published: "2026-12-08T00:00:41+08:00"
sources: [{"title": "ms5573/agent-outcome-observability", "url": "https://github.com/ms5573/agent-outcome-observability"}]
---
<p lang="zh-CN">一次 Agent 运行结束后，审核员可能还得重新查一遍工单。Marc Smith 的 agent-outcome-observability 用一个 Python 工具把 JSONL 执行轨迹和 CSV 工单结果关联起来。这样，同一批任务的运行完成率和延迟，可以与纯人工、采纳 Agent 结果、拒绝 Agent 结果三种情况下的人工调查耗时放在一起看。</p>

<p lang="en">An agent can finish a run and still leave a reviewer to investigate the case again. Marc Smith’s agent-outcome-observability is a Python tool that joins JSONL execution traces to CSV case outcomes. It puts completion rates and latency alongside the time people spend investigating cases handled manually, cases where they accept the agent’s output and cases where they reject it.</p>

<p lang="zh-CN">如果团队已有运行日志，可以先给验收表补上与日志对应的工单 ID、验收结果、人工处理时间和拒绝原因。有了这些记录，就能按拒绝原因比较人工返工和被拒运行的模型支出，再决定先查哪类错误。项目展示的 600 个案例全部是合成数据，案例里的拒绝比例和耗时只用于演示这种比较。<a href="https://github.com/ms5573/agent-outcome-observability">项目仓库</a></p>

<p lang="en">If your team already keeps execution logs, start by recording the matching case ID, acceptance decision, human handling time and rejection reason in the review table. That lets you compare rework and model spend on rejected runs by reason before deciding which defect to investigate first. All 600 cases in the project’s example are synthetic. Their rejection rates and timings illustrate the comparison. <a href="https://github.com/ms5573/agent-outcome-observability">Project repository</a></p>
