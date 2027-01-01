---
category: "open-source"
summaryEn: "SQLite-backed replicas offer a documented way to rehearse agent actions against Stripe and GitHub without cloud API keys."
summaryZh: "SQLite 支撑的本地副本提供了一种无需云端 API 密钥、演习 Stripe 和 GitHub 操作的思路。"
tags: ["ai-agents", "testing", "sqlite"]
titleEn: "VeriTwin puts Stripe and GitHub replicas to work in local agent tests"
titleZh: "用本地 Stripe 和 GitHub 副本演习 Agent 操作"
type: "open-source"
version: "README verified 2027-01-01"
verified: "2027-01-01"
status: "current"
tested: false
project: "1b67b845e603a2a37704614a49e4601d106ad14e1bf625610e4633ec52a4c5a3"
editorial: {"score": 70, "tier": "standard", "audience": "core"}
published: "2027-01-01T14:00:26+08:00"
sources: [{"title": "MuhammadAashirAslam/VeriTwin", "url": "https://github.com/MuhammadAashirAslam/VeriTwin"}]
---
<p lang="zh-CN">测试会操作 Stripe 或 GitHub 的 AI agent 时，<a href="https://github.com/MuhammadAashirAslam/VeriTwin">VeriTwin</a> 提供了一个不用真实账户做演习的思路：项目 README 描述了以本地 SQLite 保存状态的服务副本，可注入故障、保存快照并回滚，再根据最终数据库状态评估 agent 的行为。</p>

<p lang="en">For an AI agent that operates on Stripe or GitHub, <a href="https://github.com/MuhammadAashirAslam/VeriTwin">VeriTwin</a> offers a way to rehearse without acting on a real account. Its README describes local service replicas backed by SQLite, with fault injection, snapshots and rollback, followed by evaluation against the final database state.</p>

<p lang="zh-CN">项目提供无需云端 API 密钥的演示，要求 Python 3.12 或更新版本，并采用 Apache-2.0 许可证。这是一项基于项目文档的发现，尚未经实际运行验证；本地副本也不能代替与真实线上服务的集成测试。</p>

<p lang="en">The project provides a demo that needs no cloud API keys, requires Python 3.12 or later, and is licensed under Apache-2.0. This description is based on the project documentation; we have not run it. Local replicas also cannot replace integration tests against the real online services.</p>
