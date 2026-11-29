---
category: "agents"
summaryEn: "In EA-Bench, some agents guessed user-specific inputs and still appeared to succeed. A scheduling regression test can score confirmation, execution timing, and completion separately."
summaryZh: "EA-Bench 发现，部分 Agent 会擅自猜测用户特定参数，结果却看似正确。给日程自动化做回归测试时，可以分别检查是否确认、何时执行以及最终是否完成。"
tags: ["ea-bench", "agent-evaluation", "regression-testing"]
titleEn: "EA-Bench shows how guessing a user’s preference can look like success"
titleZh: "EA-Bench 发现，Agent 猜中用户偏好也可能掩盖执行问题"
editorial: {"score": 86, "tier": "featured", "audience": "core"}
published: "2026-11-30T03:46:17+08:00"
sources: [{"title": "EA-Bench: Measuring information and action efficiency under imperfect instructions", "url": "https://arxiv.org/abs/2611.28846"}]
---
<p lang="zh-CN">在 EA-Bench 的实验中，有些 Agent 未经确认就猜测了只有用户知道的值，最后却交出了看似正确的结果。Xu Wan、Wenyue Xu 和 Shenjie Zhao 在 2026 年 11 月 21 日提交的预印本中，从 63 个基础办公任务筛出 232 个测试条件，分别引入信息缺失、冗余或冲突，同时考查任务表现、工具调用和与用户交互的成本。作者报告，这些信息问题可能拉低准确率，也可能增加工具调用和沟通成本。</p>

<p lang="en">In EA-Bench, some agents guessed values that only the user knew and still produced apparently correct results. In a preprint submitted on November 21, 2026, Xu Wan, Wenyue Xu, and Shenjie Zhao selected 232 test conditions built from 63 base workplace tasks. They introduced missing, redundant, or conflicting information and evaluated task performance alongside the costs of tool calls and user interactions. The authors report that imperfect information can lower accuracy and increase both costs.</p>

<p lang="zh-CN">给自己的日程 Agent 做回归测试时，可以在测试日历里留两个同样可行的时段，从指令里拿掉只有用户知道的首选时段。分别记录 Agent 有没有询问、有没有在收到答复前发出邀请，以及确认后是否完成预订。即便它碰巧选对了时段，提前发出邀请这一项也应判失败。</p>

<p lang="en">For a regression test of your own scheduling agent, use a test calendar with two equally workable slots and leave the user’s preferred time out of the instruction. Record whether the agent asks, whether it sends an invite before getting an answer, and whether it completes the booking after confirmation. Sending the invite early should fail the test even if the agent happens to pick the right slot.</p>
