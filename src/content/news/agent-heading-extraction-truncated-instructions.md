---
category: "coding"
summaryEn: "A local agent’s odd answer led its developer to repeated input token counts and a missing instruction. The case shows what to compare when a multi-step run succeeds but answers the wrong question."
summaryZh: "本地 Agent 答非所问后，开发者从重复的输入 token 数追到了丢失的指令。这个案例说明，多步骤流程没有报错时该怎样交叉检查调用。"
tags: ["agents", "observability", "prompt-truncation"]
titleEn: "The agent thanked the user instead of extracting headings"
titleZh: "Agent 没有提取标题：重复的 token 数指向丢失的指令"
blocks: [{"kind": "notice", "text": {"en": "Reusable call record\nOriginal task: [task as submitted]\nInput sent to the model: [captured input, or where to find it]\nInput tokens: [count]\nModel answer: [answer]\nFinding: [whether the instruction is present and what the evidence supports]\n\nBriefSmith v1 example\nOriginal task: List an article’s headings.\nInput sent to the model: The author reports that the opening instruction was truncated; the full captured input is not included in the supplied excerpt.\nInput tokens: More than one third of v1 calls recorded exactly 2,050; the excerpt does not identify the count for this particular call.\nModel answer: “Thank you for sharing this detailed information.”\nFinding: The author attributed the failure to truncation. The repeated count is a lead, not proof by itself.", "zh": "可复用的调用记录\n原始任务：[提交的任务]\n实际发送给模型的输入：[捕获的输入，或记录所在位置]\n输入 token 数：[数量]\n模型回答：[回答]\n检查结论：[指令是否存在，以及证据支持什么结论]\n\nBriefSmith v1 填写示例\n原始任务：列出一篇文章的标题。\n实际发送给模型的输入：作者报告开头的指令被截掉；所给摘录未包含完整的捕获输入。\n输入 token 数：v1 超过三分之一的调用恰好记录为 2,050；摘录未说明这一次调用的具体数量。\n模型回答：「谢谢分享这些详细信息。」\n检查结论：作者将失败归因于截断；重复的数量是线索，本身不能证明截断。"}, "title": {"en": "Call inspection record", "zh": "调用检查记录"}}]
type: "workflows"
version: "BriefSmith v1"
verified: "2026-12-15"
status: "current"
tested: false
editorial: {"score": 74, "tier": "standard", "audience": "core"}
published: "2026-12-15T04:00:26+08:00"
sources: [{"title": "I asked my AI agent for headings. It replied \"Thank you for sharing.\"", "url": "https://dev.to/thevediwho/i-asked-my-ai-agent-for-headings-it-replied-thank-you-for-sharing-3j4l"}]
---
<p lang="zh-CN">让 Agent 提取文章标题，它却回答「谢谢分享」。开发者 Vaibhav Dwivedi 在 <a href="https://dev.to/thevediwho/i-asked-my-ai-agent-for-headings-it-replied-thank-you-for-sharing-3j4l">BriefSmith 的排查记录</a>中说，提示词过长导致开头的指令被截掉，模型没有看到问题；应用没有报错，后续审稿步骤仍给最终简报打了 8/10。</p>

<p lang="en">Asked to extract article headings, an agent replied, “Thank you for sharing.” In his <a href="https://dev.to/thevediwho/i-asked-my-ai-agent-for-headings-it-replied-thank-you-for-sharing-3j4l">account of debugging BriefSmith</a>, developer Vaibhav Dwivedi says an overlong prompt lost the instructions at its beginning, so the model never saw the question. The application reported no error, and a later review step still scored the final brief 8/10.</p>

<p lang="zh-CN">线索是输入 token 数的异常聚集：作者报告，v1 超过三分之一的模型调用恰好记录了 2,050 个输入 token。BriefSmith 使用 LangGraph，在 16 GB 内存的 M1 MacBook 上通过 Ollama 运行 Qwen2.5 7B。排查类似问题时，可以用下方记录对照调用输入、原始任务和回答，检查关键指令是否还在。重复的 token 数本身只是线索，不能单独证明发生了截断。</p>

<p lang="en">The clue was a cluster in input token counts: the author reports that more than a third of v1 model calls recorded exactly 2,050 input tokens. BriefSmith used LangGraph with Qwen2.5 7B through Ollama on an M1 MacBook with 16 GB of memory. To investigate a similar failure, use the record below to compare the call’s input, original task, and answer and check whether the essential instruction survived. A repeated token count is a clue, not proof of truncation on its own.</p>
