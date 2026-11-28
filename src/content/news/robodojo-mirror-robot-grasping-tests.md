---
category: "models"
summaryEn: "Five robot policies lost ground in reflective scenes. A matching nonreflective panel helped the RoboDojo-Mirror authors investigate failures that direct contact alone could not explain."
summaryZh: "五种机器人策略在反射场景中的成功率均有下降。RoboDojo-Mirror 用同形状的非反射面板作对照，找出了仅靠碰撞难以解释的失败。"
tags: ["robotics", "manipulation", "evaluation"]
titleEn: "A mirror can throw off a robot arm without touching it"
titleZh: "机械臂没撞上镜子，抓取也可能失败"
editorial: {"score": 83, "tier": "standard", "audience": "vertical"}
published: "2026-11-29T04:02:12+08:00"
sources: [{"title": "Embodied AI Fails the Mirror Test: How a Simple Mirror Breaks Robot Policies", "url": "https://arxiv.org/abs/2611.33010"}]
---
<p lang="zh-CN">机械臂没有碰到镜板，操作依然可能失败。RoboDojo-Mirror 预印本 v1 用几何形状匹配的非反射面板作对照，作者报告，50%–88% 的镜面特有失败没有记录到机器人与面板接触。部分失败轨迹符合两种表现：机器人朝倒影移动，或对真实物体的位置判断有偏差。</p>

<p lang="en">A robot arm can fail a manipulation task without touching the mirror. In v1 of the RoboDojo-Mirror preprint, the authors used geometrically matched nonreflective panels as controls and reported no recorded robot–panel contact in 50%–88% of mirror-specific failures. Some failed trajectories were consistent with the robot moving toward a reflection or misjudging the location of a real object.</p>

<p lang="zh-CN">基准固定了任务目标、成功标准和策略检查点。相对无镜基线，五种受测策略各自在三种反射布置上的平均成功率降幅为 10.8–56.7 个百分点，镜面台面的降幅最高达到 62.5 个百分点。做桌面抓取验收时，可沿用无镜、镜面和同形状非反射面板三组条件，同时查看接触记录和运动轨迹，判断失败时机械臂碰到了什么、又朝哪里移动。</p>

<p lang="en">The benchmark held task objectives, success criteria, and policy checkpoints fixed. Relative to the mirror-free baseline, the five policies saw average success-rate drops of 10.8–56.7 percentage points across three reflective setups. The drop reached 62.5 points on the mirrored tabletop. For tabletop grasping acceptance tests, the same three-way comparison—no mirror, a mirror, and a matching nonreflective panel—lets teams check both what the arm touched and where it was headed when a task failed.</p>
