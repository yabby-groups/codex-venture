---
category: "models"
summaryEn: "CALVIN-MAX pairs three runs per case to measure how much a disturbance costs and how much its timing matters. The authors detected a timing effect for changes to visual input."
summaryZh: "CALVIN-MAX 为每个案例配对三组运行，分别衡量扰动本身和出现时机的影响。作者在视觉输入变化中检出了时机效应。"
tags: ["robotics", "robustness", "benchmarks"]
titleEn: "CALVIN-MAX finds a smaller success drop when visual input changes mid-motion"
titleZh: "CALVIN-MAX 发现，运动中视觉输入变化，比开动前就变化更少影响成功率"
blocks: [{"items": [{"en": "Run the instruction without a perturbation to establish a baseline.", "zh": "无扰动运行指令，记录基线。"}, {"en": "Apply the change at the start of the instruction and compare against the baseline to measure the cost of the change.", "zh": "在指令开始时引入变化，与基线比较，估计变化本身的代价。"}, {"en": "Apply the same change during motion and compare against the second run to isolate the effect of timing.", "zh": "在运动中引入同样的变化，与第二组比较，估计时机的影响。"}], "kind": "workflow", "title": {"en": "Three matched runs per test case", "zh": "每个测试案例做三组配对运行"}}]
editorial: {"score": 81, "tier": "standard", "audience": "vertical"}
published: "2026-11-29T11:45:43+08:00"
sources: [{"title": "CALVIN-MAX: When Does a Mid-Execution Change Hurt a Robot Policy?", "url": "https://arxiv.org/abs/2611.31868"}]
---
<p lang="zh-CN">在 CALVIN-MAX 的评测中，视觉输入变化发生在机械臂运动途中时，受影响指令的成功率降幅比变化从指令开始就存在时少 5.4 个百分点。对场景本身或机器人发生的变化，作者未检出时机效应。</p>

<p lang="en">In CALVIN-MAX, a change to visual input caused a 5.4-percentage-point smaller drop in success on the affected instruction when it arrived during motion than when it was present at the start of the instruction. The authors found no detectable timing effect for changes to the scene itself or to the robot.</p>

<p lang="zh-CN">这篇预印本为 CALVIN 的五指令任务链构建了 7,828 个案例，并在每个策略的 1,526 个留出案例上评测了十个已发布策略。对这些策略做鲁棒性评测时，只比较正常运行和运动中受扰运行，会把扰动本身和出现时机的影响混在同一个数字里。CALVIN-MAX 加入了指令起点已经存在同一扰动的一组运行，让这两个问题可以分别评分。</p>

<p lang="en">The preprint builds 7,828 cases on CALVIN’s five-instruction chains and evaluates ten released policies on 1,526 held-out cases per policy. Comparing an undisturbed run with one disturbed mid-motion folds the cost of the change and the effect of its timing into a single number. CALVIN-MAX adds a run with the same disturbance already present at the start of the instruction, so the two effects can be scored separately.</p>
