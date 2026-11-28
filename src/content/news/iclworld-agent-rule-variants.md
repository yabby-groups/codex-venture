---
category: "agents"
summaryEn: "ICLWorld gives each task three rule variants. In the reported computer-use tests, GPT-6 Astra passed all three on 38% of tasks."
summaryZh: "ICLWorld 为每项任务设置三个规则版本。论文报告，GPT-6 Astra 在 38% 的电脑操作任务上通过了全部三个版本。"
tags: ["computer-use", "in-context-learning", "agent-evaluation"]
titleEn: "Can a computer-use agent adapt when the user changes the rule?"
titleZh: "用户换条规则，电脑操作 Agent 会跟着变吗？"
editorial: {"score": 83, "tier": "standard", "audience": "core"}
published: "2026-11-29T06:45:16+08:00"
sources: [{"title": "ICLWorld: Benchmarking In-Context Learning of Agents from Digital to Physical Worlds", "url": "https://arxiv.org/abs/2611.32649"}]
---
<p lang="zh-CN">在 ICLWorld 的电脑操作测试中，论文报告 GPT-6 Astra 的单次运行成功率为 76%，而三个规则版本全部通过的任务占 38%。前一个数字按运行计，后一个按任务计。每项任务都提供三种规则版本，因此评测可以追问同一个 Agent 能否随用户规则改变实际操作。</p>

<p lang="en">In ICLWorld’s computer-use tests, the authors report that GPT-6 Astra succeeded in 76% of runs and passed all three rule variants on 38% of tasks. The first figure counts runs and the second counts tasks. Each task has three rule variants, letting the benchmark check whether the same agent changes what it does when the user’s rule changes.</p>

<p lang="zh-CN">作者共设计了 160 项电脑和机器人操作任务，覆盖 30 个环境。规则通过文字或视频给出，评测从复做演示延伸到新实例和未见环境。给自己的电脑操作流程做验收时，可以保持界面和目标一致，只替换一条用户规则，检查 Agent 的实际操作有没有跟着变，再换一个实例重复检查。</p>

<p lang="en">The authors designed 160 computer-use and robotics tasks across 30 environments. Rules are delivered as text or video, and the evaluation ranges from replaying demonstrations to handling new instances and unseen environments. To apply that idea to a computer-use workflow, keep the interface and goal fixed, swap one user rule, and check whether the agent’s actual actions change accordingly. Then repeat the check on a new instance.</p>
