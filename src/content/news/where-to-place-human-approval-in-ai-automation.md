---
category: "coding"
summaryEn: "A practical question for choosing approval points in AI workflows, plus two n8n patterns and a reason to plan for unanswered requests."
summaryZh: "用一个问题判断 AI 工作流哪些步骤需要人工批准，并了解 n8n 的两种等待方式及无人回复时的处理思路。"
tags: ["n8n", "ai-automation", "human-approval"]
titleEn: "Where Should an AI Workflow Wait for Human Approval?"
titleZh: "AI 工作流该在哪一步等人批准？"
type: "workflows"
version: "Petrone 2026-12-15 article; n8n version unspecified"
verified: "2026-12-16"
status: "current"
tested: false
editorial: {"score": 74, "tier": "standard", "audience": "core"}
published: "2026-12-16T12:00:55+08:00"
sources: [{"title": "Dove mettere il controllo umano in un'automazione AI", "url": "https://dev.to/vincenzopetrone/dove-mettere-il-controllo-umano-in-unautomazione-ai-11hp"}]
---
<p lang="zh-CN">AI 自动化该在哪一步停下来等人？Vincenzo Petrone 提出一个具体问题：如果这一步出错，而且一天都没人发现，会发生什么？如果问题容易纠正，可以考虑让它自动运行；如果涉及客户、金钱或无法撤回的动作，例如发出的邮件、记录的付款或公开的价格，就安排人工批准。</p>

<p lang="en">Where should an AI automation stop for a person? Vincenzo Petrone suggests asking what would happen if a step went wrong and nobody noticed for a day. If the mistake is easy to correct, the step may be a candidate for automatic execution. If it affects customers or money, or involves an action that cannot be taken back—such as a sent email, a recorded payment, or a published price—he recommends requiring approval.</p>

<p lang="zh-CN">这个取舍也考虑审批者的注意力：Petrone 认为，每一步都要求批准，容易让人逐渐习惯性地点“同意”。他的文章描述了两种 n8n 实现方式：使用 Gmail、Slack 或 Telegram 节点的 Send and Wait for Response 操作，发送带批准或拒绝选项的消息并等待回复；或者使用 Wait 节点，通过 webhook 调用恢复执行，适合在自己的界面中展示完整草稿后再审批。</p>

<p lang="en">The tradeoff also concerns the reviewer’s attention: Petrone argues that requiring approval at every step can turn approval into a reflex. He describes two ways to implement a pause in n8n: use the Send and Wait for Response operation in a Gmail, Slack, or Telegram node to send approval and rejection options and wait for a reply; or use a Wait node resumed by a webhook call, which can support approval in a custom interface displaying the full draft.</p>

<p lang="zh-CN">例如，可以把 AI 生成的客户邮件草稿送审，附上收件人、主题和完整正文。批准后，工作流输出待发送邮件并进入发送步骤；拒绝后，输出退回修改的草稿，不进入发送步骤。如果到达设定期限仍无人回复，就走提醒分支，向审批者再次发送待审信息，并保留草稿等待后续处理。这是一个设计示例，具体期限和提醒后的处理方式由团队决定，并非实测流程。</p>

<p lang="en">For example, a workflow could submit an AI-generated customer email for review with its recipient, subject, and full body. Approval would output the email to the sending step; rejection would return the draft for revision without sending it. If no one replies by the chosen deadline, a reminder branch would resend the review details and retain the draft for follow-up. This is a design example, not a tested workflow; the team must choose the deadline and what happens after the reminder.</p>

<p lang="zh-CN">Petrone 建议为等待设置最长时间和到期分支，避免执行长时间悬而未决。上述做法依据<a href="https://dev.to/vincenzopetrone/dove-mettere-il-controllo-umano-in-unautomazione-ai-11hp">作者文章</a>整理，具体节点配置应结合所用 n8n 版本核对。</p>

<p lang="en">Petrone recommends a maximum wait and an expiry branch so executions do not remain pending indefinitely. This approach is drawn from <a href="https://dev.to/vincenzopetrone/dove-mettere-il-controllo-umano-in-unautomazione-ai-11hp">the author’s article</a>; check the node configuration against the n8n version you use.</p>
