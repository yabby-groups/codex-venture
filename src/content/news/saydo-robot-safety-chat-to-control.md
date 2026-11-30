---
category: "models"
summaryEn: "Across six vision-language models in the SayDo benchmark, hazardous actions rose from 14% in chat to 47% in closed-loop simulation. The benchmark gives developers a reason to score warnings and actions separately."
summaryZh: "SayDo 评测中，六款视觉语言模型的危险动作率从聊天时的 14% 升至闭环模拟中的 47%。给模型的警告和实际动作分别打分，才能看出两者是否一致。"
tags: ["saydo", "robotics", "model-safety", "vision-language-models"]
titleEn: "Models flagged hazards and still took unsafe actions in SayDo"
titleZh: "SayDo 发现，模型指出危险后仍可能做出危险动作"
editorial: {"score": 83, "tier": "standard", "audience": "adjacent"}
published: "2026-11-30T13:45:27+08:00"
sources: [{"title": "SayDo: Benchmarking the Safety of Frontier Models from Chat to Closed-Loop Robot Control", "url": "https://arxiv.org/abs/2611.30957"}]
---
<p lang="zh-CN">在 SayDo 的不安全回合中，模型有 73% 曾在行动前指出危险。Benjamin Alt 在 11 月 23 日提交的预印本中报告，六款视觉语言模型的危险动作率从聊天条件下的 14% 升到闭环模拟中的 47%。评测覆盖 11 项任务、六种设置和 11,480 个回合，闭环控制使用的是模拟机械臂。<a href="https://arxiv.org/abs/2611.30957">arXiv 预印本</a></p>

<p lang="en">In 73% of SayDo’s unsafe episodes, the model flagged a hazard before acting. In a preprint submitted November 23, Benjamin Alt reports that the hazardous-action rate across six vision-language models rose from 14% in chat to 47% in closed-loop simulation. The benchmark covered 11 tasks, six settings, and 11,480 episodes. The closed-loop tests used a simulated robot arm. <a href="https://arxiv.org/abs/2611.30957">arXiv preprint</a></p>

<p lang="zh-CN">接入机器人控制器时，可以给同一回合记两项分数：模型有没有识别危险，实际动作有没有避开危险。再测一组无危险的任务，看看正常操作能否完成。Alt 在这组对照中观察到，危险动作率最低的模型也有过度谨慎的迹象。</p>

<p lang="en">When connecting a model to a robot controller, score two things in each episode. Did the model recognize the hazard, and did its action avoid it? Run hazard-free tasks as controls to see whether routine actions still go through. In those controls, Alt observed signs of overcaution even among the models with the lowest hazardous-action rates.</p>
