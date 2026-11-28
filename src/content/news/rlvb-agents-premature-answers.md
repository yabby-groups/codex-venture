---
category: "agents"
summaryEn: "RLVB uses evidence the simulator can verify to reward agents for continuing a search or committing to an answer. The authors report improvements over the base models in all nine evaluations."
summaryZh: "RLVB 根据模拟器可核定的证据，奖励 Agent 在证据不足时继续搜索、在证据充分时提交。作者报告，九组评估的结果均优于对应的基础模型。"
tags: ["agent-evaluation", "reinforcement-learning", "visual-reasoning"]
titleEn: "An agent can submit while several answers still fit the evidence"
titleZh: "证据还指向几个可能答案，Agent 就交卷了"
editorial: {"score": 83, "tier": "standard", "audience": "core"}
published: "2026-11-29T05:01:54+08:00"
sources: [{"title": "Lazy Agents Answer Against Their Own Beliefs: Reinforcement Learning with Verifiable Beliefs Teaches Them to Act on What They Believe", "url": "https://arxiv.org/abs/2611.32884"}]
---
<p lang="zh-CN">在一组只能通过小窗口查看场景的视觉谜题里，研究者发现，Agent 有时刚列出几个可能答案，就提交了其中一个。只按最终答案给分时，猜中和查到足够证据后答对能拿到同样的奖励。</p>

<p lang="en">In visual puzzles where agents can inspect a scene only through a small window, researchers observed agents committing to an answer even as they listed several possibilities. When the reward depends solely on the final answer, a lucky guess earns the same score as a correct answer backed by sufficient evidence.</p>

<p lang="zh-CN">可验证信念强化学习（RLVB）用模拟器计算的答案后验分布来给奖励。证据仍允许多个答案时，奖励继续探索。证据足够时，奖励提交。这个信号由模拟器提供，独立于 Agent 写下的判断。作者报告，三种视觉语言模型在三个基准上组成的九组评估，相比各自的基础模型均有提升。</p>

<p lang="en">Reinforcement Learning with Verifiable Beliefs (RLVB) uses the answer posterior computed by the simulator to set the reward. It rewards further exploration while the evidence allows several answers and rewards submission once the evidence is sufficient. The signal comes from the simulator independently of the agent’s written assessment. The authors report improvements over the corresponding base model in all nine evaluations across three vision-language models and three benchmarks.</p>

<p lang="zh-CN">如果任务可以根据已取得的证据核定还有哪些答案成立，评测时就可以在首次提交处记一笔：当时还有几个候选？这样，最终答对的轨迹里也能找出过早提交的案例。论文中的训练奖励依赖模拟器能够精确计算后验分布。</p>

<p lang="en">If your task lets you determine which answers are still consistent with the evidence collected so far, record how many remain when the agent first submits. That exposes premature submissions even among runs that end with the right answer. The training reward in the paper depends on a simulator that can compute the exact posterior.</p>
