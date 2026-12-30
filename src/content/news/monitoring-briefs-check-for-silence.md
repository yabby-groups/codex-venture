---
category: "agents"
summaryEn: "Separate the last attempt from the last successful observation so an automated brief can expose checks that have gone quiet."
summaryZh: "分别记录上次尝试和上次成功，让自动化简报能暴露已经静默的检查。"
tags: ["monitoring", "automation", "alerts"]
titleEn: "Make a monitoring brief reveal when checks go quiet"
titleZh: "让监控简报发现已经静默的检查"
type: "workflows"
version: "Wyaa personal monitoring audit, December 2026"
verified: "2026-12-30"
status: "current"
tested: false
editorial: {"score": 75, "tier": "standard", "audience": "core"}
published: "2026-12-30T08:08:51+08:00"
sources: [{"title": "I audited my own monitoring with 20 yes/no questions. Silence was lying.", "url": "https://dev.to/wyaaops/i-audited-my-own-monitoring-with-20-yesno-questions-silence-was-lying-1bf2"}]
---
<p lang="zh-CN">一份写着「没有告警」的简报，可能只是因为检查已经停了。Wyaa 在自述的个人监控系统审计中，把令牌过期、传感器失效和定时任务停跑列为可能造成静默的原因。要让简报区分正常与无人观察，先分别记录每项检查的上次尝试时间和上次成功时间；只有拿到新鲜、有效的观测数据，才更新后者。</p>

<p lang="en">A brief that says “no alerts” may simply mean the checks have stopped. In an account of auditing a personal monitoring system, Wyaa identifies expired tokens, failed sensors, and unscheduled jobs as possible causes of silence. To distinguish healthy conditions from a lack of observation, record each check’s last attempt and last success separately, and advance the latter only after a fresh, valid observation.</p>

<p lang="zh-CN">可以用一组假设数据检查简报是否暴露了这个区别：现在是 10:00，三项检查的间隔均为 30 分钟。检查 A 上次尝试和成功都是 09:50；B 上次尝试是 09:55，但上次成功是 09:20；C 上次尝试和成功都是 08:50。按上次成功距今的时间，并采用作者「超过一个间隔为逾期、超过两个间隔为失败」的示例阈值，A 正常，B 逾期 40 分钟，C 失败、已有 70 分钟没有成功观测。B 虽然刚尝试过，仍不能算作成功。</p>

<p lang="en">A hypothetical set of inputs can test whether the brief exposes that distinction. Suppose it is 10:00 and three checks each run every 30 minutes. Check A last attempted and succeeded at 09:50; B last attempted at 09:55 but last succeeded at 09:20; C last attempted and succeeded at 08:50. Measuring time since the last success, and applying the author’s example thresholds of overdue after one interval and failed after two, A is healthy, B is overdue with its last success 40 minutes ago, and C is failed with no successful observation for 70 minutes. B’s recent attempt does not count as a success.</p>

<p lang="zh-CN">这组数据可以生成这样的简报：「覆盖情况：3 项检查中 1 项正常、1 项逾期、1 项失败。B 上次成功距今 40 分钟；C 上次成功距今 70 分钟。」<a href="https://dev.to/wyaaops/i-audited-my-own-monitoring-with-20-yesno-questions-silence-was-lying-1bf2">Wyaa 的清单</a>建议把覆盖情况放在问题列表之前，并写出过期检查及持续时间。告警按状态变化发送，包括恶化、恢复或故障类型改变；非紧急的夜间发现保留时间戳，等到早上处理。作者的系统由规则决定严重程度，模型只负责措辞。这些是作者描述的设计选择和建议，并非经过本文独立验证的运行结果；时间阈值与夜间规则需要按自己的系统调整。</p>

<p lang="en">Those inputs could produce this brief: “Coverage: 1 of 3 checks healthy, 1 overdue, 1 failed. B last succeeded 40 minutes ago; C last succeeded 70 minutes ago.” <a href="https://dev.to/wyaaops/i-audited-my-own-monitoring-with-20-yesno-questions-silence-was-lying-1bf2">Wyaa’s checklist</a> puts coverage before the problem list and names stale checks and their durations. It recommends alerts on state transitions, including deterioration, recovery, or a different failure, and retaining timestamps for non-urgent overnight findings to handle in the morning. In Wyaa’s system, rules set severity and the model only phrases the message. These are the author’s reported design choices and recommendations, not independently verified results; adapt the timing thresholds and overnight rules to your own system.</p>
