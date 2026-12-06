---
category: "coding"
summaryEn: "Put a job ahead of your coding agent to check acceptance fields and the approval label, then use three test issues to verify when the model job starts."
summaryZh: "让编码 Agent 启动前先查验收字段和批准标签，再用三张测试工单确认模型任务只在条件齐备时启动。"
tags: ["github-actions", "coding-agents", "automation"]
titleEn: "Check issue readiness before your coding agent calls a model"
titleZh: "工单没准备好，就在编码 Agent 调用模型前退回"
type: "workflows"
version: "GitHub Issues workflow described by Kaminski on 2026-12-05"
verified: "2026-12-06"
status: "current"
tested: false
editorial: {"score": 78, "tier": "standard", "audience": "core"}
published: "2026-12-06T16:03:27+08:00"
sources: [{"title": "Guard Jobs Are Free: Four Agents, Three Human Gates, and Zero Model Calls on a Bad Request", "url": "https://dev.to/makaminski1337/guard-jobs-are-free-four-agents-three-human-gates-and-zero-model-calls-on-a-bad-request-3khp"}]
---
<p lang="zh-CN">在 Michael Kaminski 公开描述的 GitHub 工单流程里，一张未通过就绪检查的请求会被 Bash 脚本退回，此时模型调用次数是零。一项拆成五条工单的功能按他的流程要调用 16 次模型，先由产品 Agent 调用一次，再由开发、QA 和验收 Agent 分别处理五条工单。零次和 16 次都是这套流程的调用计数。<a href="https://dev.to/makaminski1337/guard-jobs-are-free-four-agents-three-human-gates-and-zero-model-calls-on-a-bad-request-3khp">作者的流程说明</a></p>

<p lang="en">In Michael Kaminski’s GitHub issue workflow, a Bash check can stop a request that fails the readiness rules before any model call. A feature split into five stories calls a model 16 times in his design, once for product planning and then five times each for development, QA, and acceptance. Those counts describe his pipeline. <a href="https://dev.to/makaminski1337/guard-jobs-are-free-four-agents-three-human-gates-and-zero-model-calls-on-a-bad-request-3khp">Kaminski’s workflow write-up</a></p>

<p lang="zh-CN">如果 GitHub Actions 已经会根据工单启动编码 Agent，就在开发任务之前加一个检查任务，并让开发任务依赖它成功完成。检查脚本读取工单当前的正文和标签，确认有你们约定的批准标签，并检查模板里的验收字段是否已填写。缺哪一项，就在运行日志里指出哪一项并让检查失败。字段是否齐全可以由脚本判断，验收条件能否验证需求留给审批人判断。</p>

<p lang="en">If GitHub Actions already starts a coding agent from an issue, add a check job and make the development job depend on its success. Have the script read the current issue body and labels, look for your approval label, and check that the acceptance fields in your template have been filled in. If a requirement is missing, name it in the run log and fail the check. The script can check for required fields, while the approver judges whether the criteria actually verify the requested behavior.</p>

<p lang="zh-CN">用三张测试工单验证接线，分别缺验收字段、缺批准标签，以及两者齐备。看运行记录里前两张是否都停在检查任务，第三张是否进入开发任务。如果模型调用藏在复用工作流里，也要核对失败时整个调用任务都被跳过。</p>

<p lang="en">Exercise the wiring with three test issues. Leave out the acceptance criteria on one, omit the approval label on another, and include both on the third. In the run history, look for the first two to stop at the check and the third to reach the development job. If a reusable workflow wraps the model call, verify that a failed check skips the entire job that invokes it.</p>
