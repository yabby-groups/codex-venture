---
category: "open-source"
summaryEn: "Ray enables cluster token authentication by default in 2.61.0. Check head startup, worker joins, and metrics collection separately when upgrading."
summaryZh: "Ray 2.61.0 默认启用集群令牌认证。升级时，head 节点启动、worker 加入和 Prometheus 抓取需要分别验证。"
tags: ["ray", "prometheus", "authentication"]
titleEn: "Ray 2.61.0 requires a token for Prometheus scraping by default"
titleZh: "Ray 2.61.0 默认要求 Prometheus 带令牌抓取指标"
editorial: {"score": 72, "tier": "standard", "audience": "vertical"}
published: "2026-12-05T16:00:22+08:00"
sources: [{"title": "Ray-2.61.0", "url": "https://github.com/ray-project/ray/releases/tag/ray-2.61.0"}]
---
<p lang="zh-CN">从 Ray 2.61.0 开始，集群默认启用令牌认证，Prometheus 指标端点也在认证范围内。如果现有抓取配置没有提供令牌，升级后即使作业能正常运行，指标抓取也可能失败。</p>

<p lang="en">Ray 2.61.0 turns on token authentication by default for clusters and their Prometheus metrics endpoints. If your scraper supplies no token, an upgrade can interrupt metrics collection even while jobs continue to run.</p>

<p lang="zh-CN">12 月 5 日由 elliot-barn 发布的版本说明区分了三种启动方式。用 ray.init() 创建本地集群时，Ray 会生成令牌。用 ray start --head 启动 head 节点时，需要提供令牌。使用 ray up 和 autoscaler 时，令牌会分发给 worker。升级验证可以分开做：先确认 head 节点能启动、worker 能加入，再检查 Prometheus 是否成功抓取指标。版本说明也给出了 RAY_AUTH_SKIP_METRICS=1，它会让指标端点接受无令牌抓取。<a href="https://github.com/ray-project/ray/releases/tag/ray-2.61.0">Ray 2.61.0 发布说明</a></p>

<p lang="en">The December 5 release notes, published by elliot-barn, distinguish three startup paths. Ray generates a token when ray.init() creates a local cluster. Starting a head node with ray start --head requires a token. With ray up and the autoscaler, the token is distributed to workers. Verify head startup and worker joins, then check Prometheus scraping separately. The notes also document RAY_AUTH_SKIP_METRICS=1, which serves the metrics endpoints without requiring a token. <a href="https://github.com/ray-project/ray/releases/tag/ray-2.61.0">Ray 2.61.0 release notes</a></p>
