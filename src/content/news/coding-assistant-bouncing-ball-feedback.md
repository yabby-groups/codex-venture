---
category: "coding"
summaryEn: "A NoteAI exercise uses one missed catch to show how a coding assistant can turn a trajectory into a predictive rule, then test it on fresh drops."
summaryZh: "NoteAI 用一次接球失误展示如何让编程助手分析轨迹、改写预测规则，再用新的落球案例检验结果。"
tags: ["coding-assistants", "python", "feedback"]
titleEn: "The catcher chased the ball—and missed its landing spot"
titleZh: "接球者追着球跑，却错过了落点"
type: "stories"
version: "NoteAI workflow version 2, 2027-01-01"
verified: "2027-01-01"
status: "current"
tested: false
editorial: {"score": 71, "tier": "standard", "audience": "core"}
published: "2027-01-01T20:06:48+08:00"
sources: [{"title": "Claude vs. Codex solving identical physics tasks", "url": "https://noteai.com/s/8TrMMnbD9IhOlh"}]
---
<p lang="zh-CN">球第一次测试时向右飞，接球者一路追到横坐标 77；球落在 62 时，它还在 74，超出了左右各五个单位的接球范围。NoteAI 用这次失误设计了一个编程助手练习：让助手分析轨迹，再改写一小段 Python 接球规则。</p>

<p lang="en">On the first test drop, the ball heads right and the catcher follows it to position 77. When the ball lands at 62, the catcher is still at 74, beyond its five-unit reach. NoteAI turned that miss into a coding-assistant exercise: inspect the trajectory, then rewrite a small Python catching rule.</p>

<p lang="zh-CN">练习保留原始程序，让新规则独立处理 100 次新的落球。按照 NoteAI 的报告，Claude Opus 5.6 和在 Codex 中运行的 GPT-6.3 Astra 都把成绩从 21 次提高到 94 次；两次运行都选择向前预测球的轨迹，并考虑球在墙边反弹。作者称剩余六球即使从第一拍全速移动也够不到。这些是项目作者报告的运行结果，不能据此给模型排名。读者可以在 <a href="https://noteai.com/s/8TrMMnbD9IhOlh">NoteAI 原项目</a>中打开两次运行，查看 Python 规则和每条轨迹。</p>

<p lang="en">The exercise keeps the original program intact and has the new rule handle 100 fresh drops on its own. NoteAI reports that Claude Opus 5.6 and GPT-6.3 Astra running in Codex both improved from 21 catches to 94. In both runs, the rule projected the ball’s path forward and accounted for wall reflections. The author says the remaining six drops were unreachable even at full speed from the first tick. These are the project’s reported runs, not a basis for ranking models. Readers can open both runs in the <a href="https://noteai.com/s/8TrMMnbD9IhOlh">original NoteAI project</a> to inspect the Python rules and every trajectory.</p>
