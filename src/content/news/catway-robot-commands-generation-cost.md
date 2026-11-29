---
category: "agents"
summaryEn: "CATWAY used 11 generations per decision to choose whether to execute, ask, or refuse. It reduced average loss in household text tests, with less consistent gains in new domains."
summaryZh: "CATWAY 每条指令生成 11 次，再决定执行、追问还是拒绝。家庭指令的文字测试损失下降，换到新领域后收益没那么稳定。"
tags: ["robotics", "decision-making", "evaluation"]
titleEn: "Eleven generations to decide whether a robot should act, ask, or refuse"
titleZh: "执行、追问还是拒绝？机器人指令实验用 11 次生成降低误判损失"
editorial: {"score": 81, "tier": "standard", "audience": "core"}
published: "2026-11-29T12:15:58+08:00"
sources: [{"title": "CATWAY: Cost-sensitive agentic three-way robot decisions with calibrated language-model confidence", "url": "https://arxiv.org/abs/2611.31694"}]
---
<p lang="zh-CN">每条指令生成 11 次，换来更低的文字决策损失。Erik Derner 于 2026 年 11 月 23 日提交的 CATWAY 预印本，用事先设定的误判代价，在执行、追问和拒绝之间作选择。论文报告，在家庭指令测试中，每条指令的平均损失为 0.28，三种基线为 0.57 至 0.83。直接提示基线每条只需生成一次。这里的损失按决策后果计分，生成次数体现的是另一项开销。</p>

<p lang="en">Eleven generations per instruction bought lower decision loss in a text-only test. In the CATWAY preprint, submitted on November 23, 2026, Erik Derner uses predefined error costs to choose whether to execute, ask, or refuse. For household instructions, the paper reports an average loss of 0.28 per item, compared with 0.57 to 0.83 for three baselines. The direct-prompt baseline used one generation per item. Loss scores the consequences assigned to decisions, while the generation count captures a separate cost.</p>

<p lang="zh-CN">CATWAY 在家庭指令上拟合后，保持设置不变，再测试两个新机器人领域和外部 TRUST-NAV 基准。新领域的 18 项比较中有 9 项显著降低损失，TRUST-NAV 的 18 项中有 10 项。142 条不安全测试指令里，CATWAY 没有选择执行。这些结果衡量的是模型在文字测试里的选择。设计指令确认流程时，可以先给误执行、误拒绝和多问一句分别定价，再用目标场景的指令判断额外生成是否划算。</p>

<p lang="en">CATWAY was fitted on household instructions and tested unchanged in two new robotics domains and on the external TRUST-NAV benchmark. It significantly lowered loss in nine of 18 comparisons in the new domains and ten of 18 on TRUST-NAV. It chose to execute none of the 142 unsafe test instructions. Those results measure choices in text-only tests. When designing a confirmation step, assign costs to mistaken execution, mistaken refusal, and an extra question, then use instructions from the target setting to judge whether the additional generations are worth it.</p>
