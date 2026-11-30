---
category: "models"
summaryEn: "DelayOPSD found larger gaps between action predictions from stale and current frames on the robot policy’s own rollouts. Training on those rollouts lifted SmolVLA’s success rate to 78.7% in a 10-step delay test."
summaryZh: "DelayOPSD 在策略自身的轨迹上看到了更明显的动作预测分歧。在 SmolVLA 的 10 步延迟测试中，用这些轨迹训练后，成功率达到 78.7%。"
tags: ["robotics", "vision-language-action", "asynchronous-inference"]
titleEn: "Expert demonstrations can hide the effect of stale frames on robot policies"
titleZh: "专家演示可能掩盖旧画面对机器人策略的影响"
editorial: {"score": 77, "tier": "standard", "audience": "vertical"}
published: "2026-11-30T15:33:46+08:00"
sources: [{"title": "DelayOPSD: On-Policy Self-Distillation from a Synchronous Teacher for Real-time Asynchronous Policies", "url": "https://arxiv.org/abs/2611.30534"}]
---
<p lang="zh-CN">机器人可以一边执行当前动作，一边规划下一段，但新动作执行时，规划所用的画面可能已经过时。Hyeonjae Kim 等人在 2026 年 11 月 23 日提交的 DelayOPSD 预印本中，对比了同一策略根据规划时和执行时画面预测的动作。两组预测在专家演示轨迹上接近，在策略自己跑出的轨迹上差异更大，失败回合尤其明显。</p>

<p lang="en">A robot can plan its next sequence of actions while executing the current one, but the frame it planned from may be stale by the time those actions begin. In the DelayOPSD preprint submitted on November 23, 2026, Hyeonjae Kim and colleagues compared the actions a policy predicted from frames captured at planning time and execution time. The predictions were close on expert demonstrations and diverged more on the policy’s own rollouts, especially in failed episodes.</p>

<p lang="zh-CN">DelayOPSD 让同一策略用执行时的画面生成训练目标，再用策略自己跑出的轨迹训练只能看到较早画面的异步版本。作者报告，在 SmolVLA 的 10 步延迟评测中，直接异步执行的成功率为 70.4%，用演示训练为 70.2%，用策略自身轨迹训练为 78.7%。验收异步执行时，可以在策略自己的闭环轨迹中施加延迟，对照两帧下的动作预测，并单独检查失败回合。</p>

<p lang="en">DelayOPSD uses the same policy with the execution-time frame to provide training targets. It trains the asynchronous version on its own rollouts, with access only to the earlier frame and the actions still in progress. In the authors’ SmolVLA test with a 10-step delay, success was 70.4% for naive asynchronous execution, 70.2% after training on demonstrations, and 78.7% after training on the policy’s own rollouts. To evaluate asynchronous execution, introduce delays during the policy’s own closed-loop rollouts, compare action predictions from the two frames, and inspect failed episodes separately.</p>
