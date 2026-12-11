---
category: "coding"
summaryEn: "Send a test order with a unique ID and look it up in the intended sheet or CRM. Then feed the workflow an empty list and check that a missing order still triggers an alert."
summaryZh: "给测试订单加一个唯一 ID，从指定表页或 CRM 回读。再让上游返回空列表，确认本该写入的订单缺失时会发出告警。"
tags: ["n8n", "workflow-testing", "automation"]
titleEn: "Did n8n write the order to the right tab?"
titleZh: "n8n 执行全绿，订单写进指定表页了吗？"
type: "workflows"
version: "适用于 n8n 订单写入流程 / n8n order-write workflows"
verified: "2026-12-11"
status: "current"
tested: false
editorial: {"score": 86, "tier": "featured", "audience": "core"}
published: "2026-12-11T08:00:41+08:00"
sources: [{"title": "Your n8n Run Said Success. Nothing Happened.", "url": "https://dev.to/bowthorpe_klintworth_d639/your-n8n-run-said-success-nothing-happened-44ba"}]
---
<p lang="zh-CN">订单 webhook 连续六小时返回 HTTP 200，n8n 的执行记录也一路全绿。Bowthorpe Klintworth 在 DEV 上写道，模型响应、JSON 解析和写表节点都跑完了，订单却进了没人看的标签页。直到客服工单进来，团队才发现问题。<a href="https://dev.to/bowthorpe_klintworth_d639/your-n8n-run-said-success-nothing-happened-44ba">原文</a></p>

<p lang="en">For six hours, the order webhook returned HTTP 200 and every n8n execution showed green. Bowthorpe Klintworth wrote on DEV that the model response, JSON parser, and spreadsheet append all completed. The order rows landed in a tab nobody checked. A support ticket finally surfaced the problem. <a href="https://dev.to/bowthorpe_klintworth_d639/your-n8n-run-said-success-nothing-happened-44ba">Original account</a></p>

<p lang="zh-CN">在测试环境里提交一笔带唯一 ID 的订单，让它走过平时的解析和写入路径。等写入步骤结束，再用单独的查询按 ID 回读。查询目标应独立设为业务约定的电子表格和标签页，或 CRM 中的目标对象，避免和写入节点共用同一个可能填错的目标配置。只查到一条匹配记录时通过。查不到或查到多条时发出告警，附上订单 ID 和预期位置，方便排查。</p>

<p lang="en">In a test environment, send an order with a unique ID through your usual parsing and write steps. Once the write step finishes, run a separate lookup by ID. Configure the lookup with the expected spreadsheet and tab, or the intended CRM object, independently of the writer. Otherwise, both steps could point to the same wrong destination. Pass the check when exactly one record matches. If you find zero matches or several, alert with the order ID and expected destination so someone can investigate.</p>

<p lang="zh-CN">再换一个订单 ID，让写入前的上游步骤返回空列表。用独立的检查流程记录这笔预期写入的订单，到约定的时限再查目标位置。把这次检查放在空列表对应的分支之外，即使该分支没有任何条目可处理，也能触发缺失告警。两次测试的预期结果分别是目标位置查到一条记录，以及查不到记录时收到告警。</p>

<p lang="en">Repeat with a fresh order ID and make the upstream step return an empty list before the write. Use a separate check to record that the order is expected, then look it up at the agreed deadline. Keep the check outside the branch that receives the empty list so it can still alert when that branch has no items to process. In the first test, expect one row at the intended destination. In the second, expect a missing-record alert.</p>
