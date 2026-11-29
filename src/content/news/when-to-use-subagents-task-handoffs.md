---
category: "agents"
summaryEn: "The third version of a preprint on subagent delegation reports that task dependencies matter more than simply adding agents. The findings suggest a practical check before splitting up a code change."
summaryZh: "一项关于子 Agent 委派的预印本在长程基准中发现，子任务之间的依赖关系会影响委派收益。拆分代码改动前，可以先列清需要同步的决定。"
tags: ["subagents", "agent-orchestration"]
titleEn: "Before spawning a subagent, can you hand the task off once?"
titleZh: "开子 Agent 前，先看这项工作能不能只交接一次"
editorial: {"score": 85, "tier": "featured", "audience": "core"}
published: "2026-11-30T04:45:34+08:00"
sources: [{"title": "When to Use Subagents", "url": "https://arxiv.org/abs/2609.19759"}]
---
<p lang="zh-CN">Yishuo Yuan 等人在 2026 年 11 月 21 日修订的《When to Use Subagents》中，用依赖图描述 Agent 的执行轨迹。如果去掉一条依赖边就能把图分成彼此独立的部分，这条边就是论文研究的委派位置。作者报告，在长程任务基准中，有这种拆分机会的轨迹更可能从子 Agent 获益，耦合紧密的轨迹往往由单个 Agent 处理得更好。增大 Agent 池或加深递归也没有带来稳定收益。<a href="https://arxiv.org/abs/2609.19759">论文</a></p>

<p lang="en">In the November 21, 2026 revision of <em>When to Use Subagents</em>, Yishuo Yuan and colleagues represent an agent’s execution trajectory as a dependency graph. If removing a dependency edge splits the graph into independent pieces, the paper treats that edge as a place to consider delegation. On long-horizon benchmarks, the authors report that trajectories with those opportunities were more likely to benefit from subagents, while tightly coupled trajectories often fared better with a single agent. Larger agent pools and deeper recursion brought no consistent gains. <a href="https://arxiv.org/abs/2609.19759">Paper</a></p>

<p lang="zh-CN">在跨模块改动里，可以先写清准备交给子 Agent 的输入、它需要交回的结果，以及双方要同步的中间决定。接口已经定好，补测试的一方就可能凭现有约定独立交付。要是接口和调用方得随着对方的每次改动反复调整，先把这部分工作留给主 Agent。</p>

<p lang="en">For a cross-module change, write down what a subagent would receive, what it must return, and which decisions both sides need to coordinate. With a stable interface, an agent writing tests may be able to work independently from the existing contract. If the interface and its callers have to change in step with each other, keep that work with the main agent for now.</p>
