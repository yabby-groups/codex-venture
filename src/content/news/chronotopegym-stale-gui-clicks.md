---
category: "agents"
summaryEn: "ChronotopeGym’s Moving Balloon test shows how a click can go stale even when it arrives on time. Four timestamps can help developers pinpoint where that happens."
summaryZh: "ChronotopeGym 的移动气球实验显示，点击即使按时送达，坐标也可能已经过时。排查误点时，四个时间点值得分开记录。"
tags: ["gui-agents", "chronotopegym", "benchmarks"]
titleEn: "Updating a pending click took a GUI agent from 0% to 100% on a moving target"
titleZh: "点击前刷新坐标，GUI 智能体在移动气球测试中从 0% 做到 100%"
editorial: {"score": 88, "tier": "featured", "audience": "core"}
published: "2026-11-29T02:45:23+08:00"
sources: [{"title": "One Step, Four Clocks: How GUI Agents Fall Out of Step", "url": "https://arxiv.org/abs/2611.31522"}]
---
<p lang="zh-CN">气球在屏幕上移动时，GUI 智能体选中的点击位置可能在界面收到动作前就过时。11 月 25 日公告的 ChronotopeGym 预印本报告，在 Moving Balloon 这项测试中，执行前更新待发送的点击位置，成功率从 0% 升到 100%，两种做法的响应时间相同。<a href="https://arxiv.org/abs/2611.31522">arXiv 预印本</a></p>

<p lang="en">When a balloon moves across the screen, the spot a GUI agent chose to click can go stale before the interface receives the action. In the ChronotopeGym preprint announced on November 25, the authors report that updating a pending click in the Moving Balloon task raised success from 0% to 100% at the same response time. <a href="https://arxiv.org/abs/2611.31522">arXiv preprint</a></p>

<p lang="zh-CN">作者在五项任务中比较了暂停、回放和实时执行。排查网页或桌面自动化的偶发误点时，可以分别记录界面变化、截图可用、智能体确定动作以及界面收到动作的时间。若截图在决策时已经过时，就检查观测环节。若目标是在动作确定后才移动，就用执行前的最新画面验证刷新坐标能否解决问题。气球实验的成功率只适用于该项基准。</p>

<p lang="en">The authors compared paused, replay, and live execution across five tasks. To diagnose intermittent misclicks in browser or desktop automation, log when the interface changes, when the screenshot becomes available, when the agent commits to an action, and when the interface receives it. If the screenshot was already stale at decision time, inspect the observation pipeline. If the target moved after the agent committed, test whether using a fresh view to update the coordinates before dispatch helps. The reported success rates apply to the balloon benchmark alone.</p>
