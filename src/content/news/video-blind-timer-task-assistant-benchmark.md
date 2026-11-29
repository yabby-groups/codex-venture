---
category: "models"
summaryEn: "A fixed timer beat the previously published mistake-detection scores cited for Ego-MC-Bench. The result gives video-assistant developers a baseline to check how much their scores depend on timing."
summaryZh: "固定计时器超过了论文汇总的 Ego-MC-Bench 已发表纠错分数。做视频助手评测时，可以用它检查模型得分有多少来自时间线索。"
tags: ["benchmarks", "video-understanding"]
titleEn: "A timer beat published mistake-detection scores in a video benchmark"
titleZh: "一个不看视频的计时器，超过了已发表的操作纠错分数"
editorial: {"score": 88, "tier": "featured", "audience": "core"}
published: "2026-11-29T19:31:46+08:00"
sources: [{"title": "Speak When You See It: Proactive Task Assistants Should Wait for Evidence, Not the Clock", "url": "https://arxiv.org/abs/2611.30895"}]
---
<p lang="zh-CN">一个从不读取视频画面的计时器，在操作纠错基准 Ego-MC-Bench 上拿到了 0.373 的错误检测 F1。它在每一步开始后第 25 秒报警，第 30 秒确认完成。按预印本作者汇总的结果，此前发表的最高错误检测 F1 为 0.27。</p>

<p lang="en">A timer that never looks at the video scored 0.373 on mistake-detection F1 in Ego-MC-Bench, a benchmark for assistants that guide people through physical tasks. It raises an alarm 25 seconds into each step and confirms completion at 30 seconds. The highest previously published mistake-detection F1 cited by the preprint’s authors was 0.27.</p>

<p lang="zh-CN">作者还用耗时、任务指令和训练集统计量构建了更强的无视频对照，同时衡量完成判断的准确率和错误检测 F1。在第二个基准 QICD 上，作者测试的 12 个零样本模型都没能超出这组对照的表现边界。评估装配引导或操作纠错助手时，可以先跑一遍只用时间和指令的基线，再比较同一段录像里耗时相同、正确性不同的样本，检查模型的判断会不会随画面里的证据而改变。<a href="https://arxiv.org/abs/2611.30895">论文预印本</a></p>

<p lang="en">The authors also built stronger video-blind baselines from elapsed time, task instructions, and training-set statistics, measuring both completion accuracy and mistake-detection F1. On QICD, the second benchmark, all 12 models they tested zero-shot fell within the performance boundary set by those baselines. If you’re evaluating an assembly or error-detection assistant, start with a baseline that uses only timing and instructions. Then compare examples from the same recording at the same elapsed time where the action is correct in one and incorrect in the other, and check whether the model’s judgment changes with the visual evidence. <a href="https://arxiv.org/abs/2611.30895">Preprint</a></p>
