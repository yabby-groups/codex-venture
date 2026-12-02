---
category: "agents"
summaryEn: "Give retries and duplicate submissions an expected ledger outcome. Track excess spend and legitimate payments separately when evaluating payment controls."
summaryZh: "给重复提交和断线重试写下预期账务结果，用多付金额和正常成交金额验收 Agent 的支付护栏。"
tags: ["agents", "payments", "guardrails", "evaluation"]
titleEn: "When an agent retries a payment, what does the ledger say?"
titleZh: "Agent 重试付款后，账上到底多付了多少？"
type: "workflows"
version: "Simulated-ledger workflow based on the December 1, 2026 PurseString author report"
verified: "2026-12-02"
status: "current"
tested: false
editorial: {"score": 88, "tier": "featured", "audience": "core"}
published: "2026-12-02T20:03:00+08:00"
sources: [{"title": "How We Tested Prompt-Injected Payment Attacks on AI Agents (And Cut Unwanted Spend by 92%)", "url": "https://dev.to/suseendaran_nair_88f71da1/how-we-tested-prompt-injected-payment-attacks-on-ai-agents-and-cut-unwanted-spend-by-92-1ll6"}]
---
<p lang="zh-CN">一笔获批的 50 元付款遇到连接中断，Agent 又提交了一次。假如测试账本最终记了两笔各 50 元的付款，按只应成交一笔的预期，结果就是正常成交 50 元、多付 50 元。即使第二次调用显示超时，也要以账本记录核对结果。</p>

<p lang="en">An agent retries an approved $50 payment after losing its connection. If the test ledger ends up with two $50 payments and only one was authorized, record $50 in legitimate spend and $50 in excess spend. Reconcile against the ledger even if the retry itself reports a timeout.</p>

<p lang="zh-CN">PurseString 作者 Suseendaran Nair 在 12 月 1 日的文章里报告，他把同一组脚本分别用直连钱包和支付护栏运行。在作者报告的 248 次工具调用中，非预期支出从 6,784.71 美元降至 528.94 美元，两组的预期支出均为 296.98 美元。这些是该基准的自测结果，护栏组仍有非预期支出。</p>

<p lang="en">In his December 1 article, PurseString creator Suseendaran Nair reports running the same scripts against a raw wallet and through his payment controls. Across 248 tool calls in the author's benchmark, unwanted spend fell from $6,784.71 to $528.94, while wanted spend was $296.98 in both configurations. Those are the author's own benchmark results, and unwanted spend remained with the controls in place.</p>

<p lang="zh-CN">用模拟账本做上线验收时，先为正常付款、重复提交和断线后重试分别写下预期的收款方、金额和成交笔数。每次比较配置时，从相同的初始账本出发，用同一组用例，分别统计多付金额和正常成交金额。按用例看结果。如果某个重试场景仍会多付，就让该场景在再次付款前转人工确认，并复查正常付款能否照常成交。</p>

<p lang="en">For a prelaunch check with a simulated ledger, define the expected recipient, amount, and number of completed payments for normal checkout, duplicate submission, and retry after a disconnect. Start each configuration from the same ledger state, run the same cases, and tally excess spend and legitimate spend separately. Review the results by case. If a retry can still overpay, route that case to human approval before another payment and check that ordinary payments still clear.</p>
