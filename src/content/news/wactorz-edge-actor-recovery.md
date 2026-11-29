---
category: "agents"
summaryEn: "In the Wactorz authors’ demo, a task retained its counter through a repair and later moved to a Raspberry Pi. That gives developers a concrete recovery check for always-on automation."
summaryZh: "Wactorz 作者演示了一个任务如何在修复后保住计数，再迁移到树莓派。验收常驻联动时，可以先检查任务重启后能否接着原来的进度运行。"
tags: ["wactorz", "raspberry-pi", "mqtt"]
titleEn: "A Wactorz task crashed, recovered, and kept counting"
titleZh: "Wactorz 的任务崩溃后，修完代码还能接着数"
editorial: {"score": 81, "tier": "standard", "audience": "core"}
published: "2026-11-29T20:04:34+08:00"
sources: [{"title": "Wactorz: Self-Writing LLM Agents That Discover, Repair, and Migrate at the Edge", "url": "https://arxiv.org/abs/2611.29619"}]
---
<p lang="zh-CN">一个负责计数的任务遇到预设的除零错误，修复代码后还能接着数。Wactorz 作者在 11 月 24 日的 arXiv 预印本记录中描述了这段演示。他们先用一句聊天指令搭起摄像头到灯的联动，再加入会出错的第二个任务。计数恢复后，作者把这个任务迁移到一台新接入的树莓派。</p>

<p lang="en">A counting task hit a deliberately planted divide-by-zero error and picked up where it left off after its code was repaired. The Wactorz authors describe the demo in their November 24 arXiv preprint record. They started with a single chat request to connect a camera to a lamp, then added the faulty second task. Once it resumed counting, they migrated it to a newly connected Raspberry Pi.</p>

<p lang="zh-CN">在 Wactorz 中，每个任务作为独立的 actor 运行。监督器只重启出错的 actor，保留的任务状态让它能从原来的计数继续。节点和任务通过 MQTT 主题协调，外部系统也可以订阅运行事件。作者报告整段演示不到四分钟，模型调用花费 0.13 美元，观测范围是这一次演示。验收自己的常驻联动时，可以先记下计数，再让单个任务退出，核对它重启后从哪个数字继续。</p>

<p lang="en">In Wactorz, each task runs as a separate actor. The supervisor restarts only the actor that failed, and retained state lets it resume counting. Tasks and nodes coordinate through MQTT topics, which also let external systems subscribe to runtime events. The authors report that this single demo took under four minutes and cost $0.13 in model usage. To test your own always-on automation, record the counter, stop one task, and check where it resumes after restarting.</p>
