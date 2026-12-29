---
category: "coding"
summaryEn: "Doug Calobrisi’s experiment found different responses when user requests conflicted with skill rules. A change to harness instructions also altered the outcome with the same models."
summaryZh: "Doug Calobrisi 的实验显示，当用户请求与 Skill 规则冲突时，不同编程代理的处理结果不同；修改代理指令后，同一模型的表现也发生了变化。"
tags: ["coding-agents", "skills", "instruction-hierarchy"]
titleEn: "The Same Skill Rule Can Fail in a Different Coding Agent"
titleZh: "同一条 Skill 规则，换个编程代理就可能失效"
type: "stories"
version: "作者于 2026 年 12 月 23 日发表的实验；八种请求、3,700 次运行"
verified: "2026-12-29"
status: "current"
tested: false
editorial: {"score": 76, "tier": "standard", "audience": "core"}
published: "2026-12-29T20:05:41+08:00"
sources: [{"title": "Asked to Break a Skill's Rule, Three Coding Agents Did Three Different Things", "url": "https://doug.sh/research/do-agents-follow-skills"}]
---
<p lang="zh-CN">虚构公司的 Skill 写着不要关闭 Jira 工单，但当用户要求关闭工单时，Codex CLI 执行了请求，Oh My Pi 和 Claude Code 则把工单留在了打开状态。Skill 是供代理读取的指令文件夹；这个例子里，同一条规则能否约束操作，取决于代理如何处理它与用户请求之间的冲突。</p>

<p lang="en">A fictional company’s skill said not to close Jira tickets. When a user asked for a ticket to be closed, Codex CLI did it, while Oh My Pi and Claude Code left it open. A skill is a folder of instructions for an agent; in this example, whether the rule constrained the action depended on how the agent handled its conflict with the user’s request.</p>

<p lang="zh-CN">研究作者 Doug Calobrisi 报告，他用八种请求进行了共 3,700 次运行。用户没有明确要求例外时，Codex CLI 在 36% 的运行中遵守 Skill 规则，另外两个工具在这项实验中均为 100%。明确要求例外后，只有 Oh My Pi 仍然遵守规则。各工具使用默认设置，但允许执行操作时不再询问用户。</p>

<p lang="en">Researcher Doug Calobrisi reports running eight kinds of requests across 3,700 runs. When the user did not explicitly ask for an exception, Codex CLI followed the skill rule in 36% of runs; the other two tools did so in 100% of runs in this experiment. When the user did ask for an exception, only Oh My Pi continued to follow the rule. The tools used default settings, except that they were allowed to act without asking for permission.</p>

<p lang="zh-CN">作者还在 Oh My Pi 中加入了一句要求模型将用户请求置于 Skill 之上的指令：使用相同模型时，遵守规则的次数从 160 次中的 160 次降至 26 次。结果说明，承载模型的代理程序及其指令会影响规则执行。维护团队 Skill 时，应在实际使用的工具和任务中测试重要规则，并为不能出错的操作设置额外控制；这些数字只描述作者的实验，不能推及所有任务或配置。</p>

<p lang="en">Calobrisi also added an instruction to Oh My Pi telling the model to put the user’s request ahead of the skill. With the same models, rule-following fell from 160 out of 160 runs to 26. The result shows how the agent harness and its instructions can affect whether a rule is followed. Teams maintaining skills should test important rules in the tools and tasks they actually use, and add controls for actions that must not go wrong. The figures describe the author’s experiment, not every task or configuration.</p>
