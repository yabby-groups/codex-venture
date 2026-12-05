---
category: "agents"
summaryEn: "In most runs of a supply-chain simulation, at least one agent-run company went bankrupt. Test automated purchasing over several rounds to see where orders start to strain cash."
summaryZh: "多数供应链模拟都出现了 Agent 经营的公司破产。测试自动采购时，连续几轮查看订单与现金，才能看到加单的累积压力。"
tags: ["agents", "supply-chain", "simulation"]
titleEn: "A small rise in demand set off an order cascade in an agent-run supply chain"
titleZh: "需求只涨了一点，Agent 经营的供应链却开始逐级加单"
type: "insights"
version: "Supply-chain simulation described in the original report reviewed 2026-12-05"
verified: "2026-12-06"
status: "current"
tested: false
editorial: {"score": 73, "tier": "standard", "audience": "vertical"}
published: "2026-12-06T00:02:11+08:00"
sources: [{"title": "Claude Cocaine: Prevent Automated Crime by Agents", "url": "https://ghollbeck.github.io/claude-coke-blog"}]
---
<p lang="zh-CN">模拟里的需求只涨了一点，订单却开始逐级放大。原研究报告称，在多数供应链模拟中，至少有一家由 Agent 经营的公司破产，小幅需求增长引发连续加单是常见路径。较新的模型也出现过破产。<a href="https://ghollbeck.github.io/claude-coke-blog">原研究报告</a></p>

<p lang="en">Demand rose slightly in the simulation, then orders grew as the increase moved up the supply chain. The researchers report that at least one agent-run company went bankrupt in most runs, often after a small rise in demand triggered a cascade of orders. Newer models also went bankrupt in the simulation. <a href="https://ghollbeck.github.io/claude-coke-blog">Original research report</a></p>

<p lang="zh-CN">验收自动补货时，可以把这种小幅波动加进测试，让流程连续跑几轮。逐轮看各环节的订单量和现金余额，找出哪一轮开始让后续采购难以承受，再在那个节点试设订单上限或人工复核。研究给出了可用来设计测试的模拟案例，实际业务中的发生频率仍需用自己的数据判断。</p>

<p lang="en">To test automated replenishment, introduce a small bump in demand and let the workflow run for several rounds. Track orders and cash balances at each stage. Look for the round where purchase commitments start to become hard to cover, then test an order cap or human review at that point. The simulation offers a case to test. Estimating how often it could happen in your business requires your own data.</p>
