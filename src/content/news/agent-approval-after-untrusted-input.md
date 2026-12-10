---
category: "agents"
summaryEn: "Flag tools that read outside text and tools that change state. Then use a log-only payment stub to check that an unapproved call stops before execution."
summaryZh: "给读取外部文字和改变状态的工具分别做标记，再用只记日志的模拟付款验证，看看没有获批的请求能否在执行前停下来。"
tags: ["ai-agents", "prompt-injection", "human-approval"]
titleEn: "Make agents ask before changing state after reading outside text"
titleZh: "Agent 读过外部邮件后，怎样让它先问再执行？"
type: "tutorials"
version: "AlwyAbdullah's tool-gating example, 2026-12-09"
verified: "2026-12-10"
status: "current"
tested: false
editorial: {"score": 81, "tier": "standard", "audience": "core"}
published: "2026-12-10T16:06:06+08:00"
sources: [{"title": "The simplest prompt-injection guard I know (about 10 lines)", "url": "https://dev.to/alwyabdullah/the-simplest-prompt-injection-guard-i-know-about-10-lines-33ep"}]
---
<p lang="zh-CN">Agent 读过外部邮件后，下一次发信、付款或删除应该先经过人工确认。AlwyAbdullah 的做法是把这条规则放在工具执行层。模型可以提出动作，执行器要在调用工具之前判断是否需要暂停。</p>

<p lang="en">Once an agent has read an external email, its next send, payment, or deletion should require human approval. AlwyAbdullah puts that rule in the tool executor. The model can propose an action, and the executor decides whether to pause before making the call.</p>

<p lang="zh-CN">先把工具按两个问题标注。它会把外部人员写的文字带进模型上下文吗？它会改变外部状态吗？例如，读取客户邮件属于前者，发送回复属于后者。一旦有外部文字进入上下文，就在本次运行中保留这一标记。带标记的运行请求执行会改变状态的工具时，先把具体动作和参数交给审批人。未获批准就记录拦截，跳过调用。</p>

<p lang="en">Label tools by asking two questions. Can this tool bring text written by an outsider into the model's context? Can it change external state? Reading customer email fits the first category, and sending a reply fits the second. Once outside text enters the context, keep that flag set for the rest of the run. When a flagged run requests a state-changing tool, show the reviewer the proposed action and its parameters. Without approval, record the block and skip the call.</p>

<p lang="zh-CN">验证时，把实际写入工具换成只记日志的替身，让测试模型在读取样例邮件后提出一笔模拟付款。检查拒绝审批时付款日志是否为空、拦截记录是否增加一条。作者报告的模拟结果正是如此，而审批回调一律放行时，模拟付款进入了日志。规则能覆盖哪些动作，取决于工具标注是否齐全，以及审批人是否逐项检查请求。<a href="https://dev.to/alwyabdullah/the-simplest-prompt-injection-guard-i-know-about-10-lines-33ep">AlwyAbdullah 的规则与模拟结果</a></p>

<p lang="en">To verify the gate, replace the real write tool with a logging stub and have a test model propose a mock payment after reading a sample email. When approval is denied, check that the payment log stays empty and the block log gains one entry. The author reports exactly that outcome in the simulation. An always-approve callback let the mock payment reach the log. Coverage depends on complete tool labels and a reviewer who examines each request. <a href="https://dev.to/alwyabdullah/the-simplest-prompt-injection-guard-i-know-about-10-lines-33ep">AlwyAbdullah's rule and simulation results</a></p>
