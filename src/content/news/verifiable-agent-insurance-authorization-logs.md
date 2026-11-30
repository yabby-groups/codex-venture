---
category: "agents"
summaryEn: "A prototype tied payouts to verified agent policy violations. It detected 63.6% of runs containing violations across three benchmarks, and the authors flagged authorization buried in chat as an obstacle."
summaryZh: "一个可验证赔付原型在三个基准中检出了 63.6% 的含违规运行。作者指出，授权信息埋在聊天里会增加事后核验的难度。"
tags: ["agent-safety", "audit-logs", "authorization"]
titleEn: "If an agent deletes a file, can its logs prove it had permission?"
titleZh: "Agent 删了文件，日志能证明它得到过授权吗？"
editorial: {"score": 87, "tier": "featured", "audience": "core"}
published: "2026-11-30T12:46:20+08:00"
sources: [{"title": "Holding Agents Accountable with Verifiable Agent Insurance", "url": "https://arxiv.org/abs/2610.18230"}]
---
<p lang="zh-CN">Agent 误删文件后，工具日志可以留下删除记录，但这次删除有没有得到授权，线索可能还在聊天里。Cheng Hua、Taro Tsuchiya、Nicolas Christin 和 Giulia Fanti 提出的 VAI 原型在共用的工具执行路径上记录轨迹。用户报告违规后，验证器核对轨迹与服务商事先写入智能合约的规则，核实违规后从托管资金中赔付。<a href="https://arxiv.org/abs/2610.18230">arXiv 预印本</a></p>

<p lang="en">After an agent deletes a file, a tool log may record the deletion while the evidence of authorization sits in a chat. The VAI prototype from Cheng Hua, Taro Tsuchiya, Nicolas Christin, and Giulia Fanti records traces through a shared tool execution path. When a user reports a violation, a verifier checks the trace against rules the provider committed to in a smart contract. A verified violation triggers a payout from escrow. <a href="https://arxiv.org/abs/2610.18230">arXiv preprint</a></p>

<p lang="zh-CN">在 11 月 22 日修订的 v2 中，作者报告，部署在以太坊二层网络上的原型在三个基准里检出了 63.6% 的含违规运行。论文指出，授权等关键信息常埋在自然语言对话中。给 Agent 开放写权限前，可以拿一条假设的删除操作检查审计记录，看能否把授权人、授权范围和实际工具调用对应起来。</p>

<p lang="en">In v2, revised November 22, the authors report that the prototype, implemented on an Ethereum layer-2 network, detected 63.6% of runs containing violations across three benchmarks. They point out that authorization and other key details often live in natural-language exchanges. Before giving an agent write access, try walking a hypothetical deletion through the audit trail and see whether you can link the call to who authorized it and what they approved.</p>
