---
category: "models"
summaryEn: "Nearly 90% of NAVSIMv1 test scenes sit within four meters of a training scene. A matched evaluation with geographically separated training data shows how much that overlap can lift scores."
summaryZh: "NAVSIMv1 近九成测试场景距某个训练场景不超过 4 米。作者用同一批留出场景做对照，量出了道路位置重叠对分数的影响。"
tags: ["autonomous-driving", "benchmarks", "navsim"]
titleEn: "NAVSIMv1 driving scores benefit from familiar roads"
titleZh: "训练时走过同一段路，NAVSIMv1 测试分数会更高"
editorial: {"score": 86, "tier": "standard", "audience": "vertical"}
published: "2026-11-29T21:32:17+08:00"
sources: [{"title": "Don't Test Where You Trained: Geographic Overlap Inflates End-to-End Driving Scores", "url": "https://arxiv.org/abs/2611.28177"}]
---
<p lang="zh-CN">按 NAVSIMv1 的原始划分，89.6% 的测试场景距某个训练场景不超过 4 米。Willi Poh、Kevin Rösch 和 Christoph Stiller 在 11 月 20 日提交的预印本中还观察到，用原始划分训练的模型会预测摄像头看不见的道路几何。相近的地理位置可能给模型提供额外线索，即使训练集和测试集使用的是不同场景。</p>

<p lang="en">In the original NAVSIMv1 split, 89.6% of test scenes lie within four meters of a training scene. In a preprint submitted November 20, Willi Poh, Kevin Rösch, and Christoph Stiller also observed that models trained on the original split predicted road geometry beyond the cameras’ view. Geographic proximity can give models an extra cue even when the training and test sets contain different scenes.</p>

<p lang="zh-CN">作者在两组模型都未见过的同一批场景上比较了两种训练划分。采用地理隔离划分后，三种传感器模型各低了 3.4 至 6.1 个 PDMS 点，无传感器基线低了 1.5 点。差距集中在原始训练路线曾经过的位置。</p>

<p lang="en">The authors compared the two training splits on the same held-out scenes, which neither set of models had seen during training. With the geographically disjoint split, the three sensor-based models scored 3.4 to 6.1 PDMS points lower, while the sensor-free baseline lost 1.5 points. The gap was concentrated in locations visited by training drives in the original split.</p>

<p lang="zh-CN">作者发布了地理隔离划分。用驾驶基准判断模型能否迁移到新区域时，可以先量测试场景离训练路线有多近，再让不同划分训练出的模型跑同一组留出场景。这样能看出分数对地理重叠有多敏感。</p>

<p lang="en">The authors released the geographically disjoint split. To assess transfer to a new area, benchmark teams can first measure how close test scenes are to training routes, then compare models trained on different splits against the same held-out scenes. That shows how sensitive the score is to geographic overlap.</p>
