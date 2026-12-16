---
category: "coding"
summaryEn: "A reported simulation shows how a per-supplier failure summary helped an agent act on an account number that had already been present in its prompts."
summaryZh: "一项作者报告的模拟实验显示，按供应商汇总失败原因后，Agent 才用上了提示中已有的账号。"
tags: ["agents", "context", "error-handling"]
titleEn: "An agent missed the same field 11 times. A task-state summary changed its next order"
titleZh: "Agent 连续 11 次漏填账号：任务状态摘要让它找到了拒单原因"
type: "workflows"
version: "AhaBench 作者报告的模拟运行"
verified: "2026-12-16"
status: "current"
tested: false
editorial: {"score": 77, "tier": "standard", "audience": "core"}
published: "2026-12-16T16:05:18+08:00"
sources: [{"title": "My agent got refused 11 times for the same missing field. A bigger model was not the fix.", "url": "https://dev.to/samuel_jefroykin_55e14037/my-agent-got-refused-11-times-for-the-same-missing-field-a-bigger-model-was-not-the-fix-4lep"}]
---
<p lang="zh-CN">供应商连续 11 次拒绝订单，原因都是缺少账号；账号却出现在 Agent 收到的全部 130 条提示中。Samuel Jefroykin 在一篇模拟经营实验记录中报告，Agent 只能看到最近 8 次操作，较早的拒单会从这个窗口消失。作者称，直接展示原始错误日志也没有改变结果。</p>

<p lang="en">A supplier rejected 11 orders for the same reason: the account number was missing, even though it appeared in all 130 prompts the agent received. In an account of a simulated business experiment, Samuel Jefroykin reports that the agent could see only its eight most recent actions, so earlier rejections disappeared from view. Showing the raw error log did not change the outcome, he says.</p>

<p lang="zh-CN">作者随后在每次提示的开头加入按供应商汇总的任务状态，用“订单被拒、缺少账号”这样的表述保留失败原因。他报告，在同一模型和随机种子的另一次运行中，Agent 第 17 天提交了账号，第 18 天订单获确认，并在模拟年度内完成 111 笔订单。</p>

<p lang="en">The author then added a per-supplier task summary to the beginning of every prompt, preserving the failure in terms such as “order refused, missing: account number.” He reports that, in another run using the same model and seed, the agent supplied the number on day 17, received confirmation on day 18, and completed 111 orders over the simulated year.</p>

<p lang="zh-CN">开发者可以用订单拒绝结果更新一条按供应商归集的摘要，例如：“供应商：A；拒单次数：11；缺失字段：账号。”再把摘要置于下一次提示开头，让 Agent 在决定如何下单时看到需要修正的条件。这是根据作者描述整理的示例；实验结果由作者报告，不证明该模式普遍有效。</p>

<p lang="en">Developers can use order rejection results to update a summary for each supplier, for example: “Supplier: A; rejections: 11; missing field: account number.” Place the summary at the beginning of the next prompt so the agent can see what needs correcting when it decides how to order. This example is adapted from the author’s description; the reported results do not establish that the pattern works generally.</p>
