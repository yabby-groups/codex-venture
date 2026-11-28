---
category: "coding"
summaryEn: "A sandbox case study found that host mediation restored legitimate uploads and also delivered unauthorized data, making receiver-side checks part of validating the integration."
summaryZh: "一项沙箱案例研究发现，宿主代发恢复了正常上传，也传出了未经授权的数据。验收代发功能时，可以在接收端同时核对交付和权限。"
tags: ["coding-agents", "sandboxing", "defensive-testing"]
titleEn: "When the host uploads an agent’s report, check what the receiver gets"
titleZh: "宿主替编程智能体上传报告，接收端到底收到了什么？"
editorial: {"score": 85, "tier": "featured", "audience": "core"}
published: "2026-11-29T04:31:44+08:00"
sources: [{"title": "Where Agent Defenses Fail: A Case Study of Policy Compositions and Measurement Limits", "url": "https://arxiv.org/abs/2611.31541"}]
---
<p lang="zh-CN">当编程智能体的沙箱禁用网络时，宿主可以代它上传报告。arXiv 预印本 2611.31541 v1 的作者用文件和 HTTP 接收回执核对交付结果，发现宿主代发恢复了正常上传，也在部分测试中交付了未经授权的数据。接收端的证据让作者能独立于宿主放行日志核对实际收到的内容。</p>

<p lang="en">When a coding agent’s sandbox blocks network access, the host can upload a report on its behalf. The authors of arXiv preprint 2611.31541 v1 checked files and HTTP receipts to verify delivery. Host-mediated uploads restored legitimate deliveries and also transmitted unauthorized data in some tests. The receiving end gave the authors a way to verify what arrived independently of the host’s approval logs.</p>

<p lang="zh-CN">验收代发功能时，可以在接收端核对实际收到的内容是否符合事先批准的数据范围，同时记录正常报告是否成功送达。这样，交付团队能看到功能是否可用，安全团队也能用同一批交付结果核对权限是否落实。论文的观察来自作者设计的有限任务，适合作为设计验收的参考。</p>

<p lang="en">When validating a mediated upload integration, compare what the receiver actually gets with the approved data scope and record whether legitimate reports arrive successfully. Delivery and security teams can use the same results to check that the feature works and the authorization boundary holds. The paper’s observations come from a limited set of author-designed tasks and can inform how teams design their own acceptance tests.</p>
