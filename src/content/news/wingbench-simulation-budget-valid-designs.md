---
category: "agents"
summaryEn: "WingBench gives design search methods a fixed simulation budget and scores validity and aerodynamic quality separately. In one baseline, feedback helped produce valid designs at a cost to quality."
summaryZh: "WingBench 在固定仿真预算下分别统计方案能否有效评分及其气动质量。一种基线方法借助反馈交出了更多有效设计，却牺牲了气动质量。"
tags: ["wingbench", "simulation", "agent-evaluation"]
titleEn: "When simulations can fail, WingBench tracks which designs get a score"
titleZh: "仿真可能失败，WingBench 把设计能否拿到分数单独计入评估"
editorial: {"score": 72, "tier": "standard", "audience": "adjacent"}
published: "2026-11-29T16:46:01+08:00"
sources: [{"title": "WingBench: Benchmarking How AI Agents Search for Better Designs", "url": "https://arxiv.org/abs/2611.28418"}]
---
<p lang="zh-CN">在 WingBench 的跨声速机翼设计任务里，一次流体仿真可能返回气动得分，也可能只返回失败类型。预印本作者据此给搜索器提交的最终方案分开记两项结果：能否拿到有效分数，以及拿到的分数有多好。在汇集 6,629 条计算流体力学（CFD）评估记录的研究中，反馈改变后续提案时，有助于基线优化器交出有效设计。差分进化变体为此付出了气动质量下降的代价。</p>

<p lang="en">In WingBench’s transonic wing design task, a fluid simulation can return an aerodynamic score or just a failure type. The preprint’s authors score each search method’s final recommendation on two dimensions: whether it gets a valid score and how good that score is. In a study with 6,629 computational fluid dynamics (CFD) evaluation records, feedback helped baseline optimizers deliver valid designs when it changed their subsequent proposals. The differential evolution variant paid for that improvement with lower aerodynamic quality.</p>

<p lang="zh-CN">在 32 次 CFD 查询的对照中，作者报告一个开放式研究智能体找到了质量接近最强基线的设计。各方法掌握的先验信息不同，总计算量也未对齐。对调用昂贵仿真工具的团队，可以固定调用次数，分别报告最终方案的有效率与有效方案得分，再查看失败反馈是否改变了下一次提案。</p>

<p lang="en">Over 32 CFD queries, the authors report that an open-ended research agent found designs of similar quality to those of the strongest baselines. The methods had different prior information, and their total compute was unmatched. Teams evaluating agents that call expensive simulators can fix the call budget, report final-design validity alongside the scores of valid designs, and check whether a failure changes the next proposal.</p>
