---
category: "coding"
summaryEn: "Use real conversations to rank assistant failures by frequency and consequence, then give reviewers the context they need to check the grader’s verdict."
summaryZh: "用真实对话按出现频率和后果给助手的失败排序，再把判分所需的上下文和结果放在一起，方便人工复核。"
tags: ["evals", "error-analysis", "claude-code"]
titleEn: "How to choose your first assistant eval from real conversations"
titleZh: "从真实对话里选出助手的第一条评测"
blocks: [{"kind": "notice", "text": {"en": "Put the relevant turns, any policy or tool result the decision depends on, the expected behavior and its rationale, the grader’s verdict, and the reviewer’s verdict and reason for any correction in the same row.", "zh": "把相关对话轮次、判断所需的业务规则或工具返回结果、预期行为及依据、自动判分、人工结论与改判理由放在同一行。"}, "title": {"en": "One review row per conversation", "zh": "一条对话用一行复核"}}]
type: "workflows"
version: "Conversation-log workflow based on the September 30, 2026 trial write-up"
verified: "2026-11-29"
status: "current"
tested: false
editorial: {"score": 79, "tier": "standard", "audience": "core"}
published: "2026-11-29T08:03:53+08:00"
sources: [{"title": "Claude’s new auto eval tool", "url": "https://hamel.dev/blog/posts/claude-auto-evals"}]
---
<p lang="zh-CN">公寓租赁助手该不该转人工？Claude 把这个问题推荐为第一条评测，但试用者还没读过对话，无法判断它是否真值得优先处理。Hamel Husain 在 2026 年 9 月 30 日发表的复盘里写道，他和 Isaac Flath 直播试用 Claude Code 的评测工具时，先接受了这个建议。到了核对标签的环节，工具让他们在 Markdown 文件里读长对话，再回聊天窗口指出哪些标签有误。下面的流程取材于这次公开复盘，本站未运行该插件。<a href="https://hamel.dev/blog/posts/claude-auto-evals">Husain 的试用复盘</a></p>

<p lang="en">Should an apartment leasing assistant hand the conversation off to a human? Claude recommended testing that first, but the reviewers hadn’t read the conversations yet and couldn’t tell whether it deserved priority. In his September 30, 2026 write-up, Hamel Husain says he and Isaac Flath accepted the suggestion during a livestreamed trial of Claude Code’s eval tooling. When it came time to check the labels, the tool asked them to read long conversations in Markdown and report incorrect labels back in chat. The workflow below draws on their published account. Codex Venture did not run the plugin. <a href="https://hamel.dev/blog/posts/claude-auto-evals">Husain’s trial write-up</a></p>

<p lang="zh-CN">先限定一个时间段，从真实日志里抽一批对话，既看转人工的，也看助手自己处理完或中途结束的。逐条记下用户想办什么、助手做了什么，以及哪里出了问题。把同类失败合并，记下各类失败在样本里出现了几次，再看后果。多问一次和让用户无法提交申请，影响不同。样本内的次数可以帮你排序。如果你特意多抽了转人工对话，就记录这个抽样条件，避免把样本占比当成整体故障率。</p>

<p lang="en">Pick a time window and sample real conversations. Include handoffs, conversations the assistant resolved on its own, and ones that ended before resolution. For each, record what the user wanted, what the assistant did, and what went wrong. Group similar failures, count how often each appears in the sample, and consider the consequences. An extra question and a blocked application have different costs. Use the counts to prioritize within the sample. If you deliberately oversampled handoffs, record that choice so the sample share isn’t mistaken for the overall failure rate.</p>

<p lang="zh-CN">选定一种失败后，把它写成可以逐条判断的规则。假如团队规定，遇到超出助手权限的请求就应转人工，复核时需要看到用户的请求、助手当时掌握的信息，以及它随后采取的动作。试判时同时放入该转和可以继续自助的案例。让复核者先按业务规则给出判断，再查看自动判分。遇到分歧时，记录决定判断的是哪句对话或哪条规则。如果同一种分歧反复出现，先补齐缺失的上下文或写清判分标准，再重跑这批样本。</p>

<p lang="en">Once you pick a failure, turn it into a rule you can apply to individual cases. Suppose your team requires a handoff when a request exceeds the assistant’s permissions. Reviewers need to see the request, what the assistant knew at the time, and what it did next. Include cases that call for a handoff and cases the assistant can still handle. Have reviewers apply the business rule before revealing the automated verdict. When they disagree with the grader, record which turn or rule determined their judgment. If the same disagreement keeps recurring, supply the missing context or clarify the grading rule, then rerun the sample.</p>
