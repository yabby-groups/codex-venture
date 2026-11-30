---
category: "models"
summaryEn: "RealICU uses full patient trajectories to label 30-minute ICU windows and treats potentially dangerous actions as a separate evaluation task. Its physician-annotated and model-extended datasets give evaluators two distinct sources of labels."
summaryZh: "RealICU 用医生回看完整病程所得的标签评估 ICU 决策，把危险行动单列为一项任务，并区分医生标注集与模型扩标集。"
tags: ["benchmarks", "clinical-ai", "evaluation"]
titleEn: "RealICU flags unsafe actions using a review of the full ICU stay"
titleZh: "RealICU 让医生回看完整病程，单独标记危险行动"
editorial: {"score": 69, "tier": "standard", "audience": "vertical"}
published: "2026-11-30T10:45:39+08:00"
sources: [{"title": "RealICU: Do LLM Agents Understand Long-Context ICU Data? A Benchmark Beyond Behavior Imitation", "url": "https://arxiv.org/abs/2605.13542"}]
---
<p lang="zh-CN">RealICU 请资深医生看完整段重症监护病程，再为每个 30 分钟窗口制作评测标签。Chengzhi Shen 等人在 2026 年 11 月 21 日修订的预印本中，把评测拆成四项：判断患者状态、识别急性问题、给出行动建议，以及识别可能带来危险的行动。医生当时采取的行动只是病程记录的一部分，回看完整病程还可以补充对潜在危险行动的判断。</p>

<p lang="en">RealICU asks senior physicians to review a patient’s full intensive care trajectory before labeling 30-minute windows for evaluation. In the preprint revised on November 21, 2026, Chengzhi Shen and colleagues define four tasks covering patient status, acute problems, recommended actions, and potentially dangerous actions. The historical record captures what clinicians did at the time. Reviewing the full trajectory also gives annotators a basis for flagging actions that could have been unsafe.</p>

<p lang="zh-CN">RealICU-Gold 收录了 94 位 MIMIC-IV 患者的 930 个窗口标注。RealICU-Scale 则用经过医生验证的语言模型标注器扩展至 11,862 个窗口。设计离线评测时，可以按标签来源分别报告结果，并单列危险建议，让读者同时看到系统识别了多少急性问题、又提出了多少危险行动。这里衡量的是离线任务表现，实际临床使用效果需要另行评估。<a href="https://arxiv.org/abs/2605.13542">论文原文</a></p>

<p lang="en">RealICU-Gold contains 930 annotated windows from 94 MIMIC-IV patients. RealICU-Scale uses a physician-validated language-model labeler to expand coverage to 11,862 windows. Teams designing offline evaluations can report results by label source and track unsafe recommendations separately, so readers can see both how many acute problems a system catches and how often it proposes dangerous actions. The benchmark measures offline task performance. Clinical outcomes require their own evaluation. <a href="https://arxiv.org/abs/2605.13542">Read the paper</a></p>
