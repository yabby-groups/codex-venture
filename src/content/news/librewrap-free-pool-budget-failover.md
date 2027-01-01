---
category: "open-source"
summaryEn: "The local gateway documents a free-pool-to-capped-paid-tier design, with failover limited to the period before streaming starts."
summaryZh: "这个本地网关尝试先用免费池、再转向封顶付费层，但故障转移只发生在流式响应开始之前。"
tags: ["opencode", "llm-gateway", "go"]
titleEn: "librewrap routes from free models to capped paid tiers"
titleZh: "免费额度耗尽后，librewrap 尝试转向封顶付费层"
type: "open-source"
version: "README, verified 2027-01-01"
verified: "2027-01-02"
status: "current"
tested: false
project: "dffadbd5038cd48c8b28bc2d29598207b81e668a3c9f8a316b60cb5837bda51a"
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2027-01-02T04:00:59+08:00"
sources: [{"title": "hzcht/librewrap", "url": "https://github.com/hzcht/librewrap"}]
---
<p lang="zh-CN">免费模型额度耗尽时，<a href="https://github.com/hzcht/librewrap">librewrap</a> 的设计是先尝试免费池，再明确转向有预算上限的付费层。项目文档将它描述为一个本地 OpenAI 兼容网关，以单个 Go 二进制文件运行，可供 OpenCode 和兼容客户端使用。</p>

<p lang="en">When a free model quota runs out, <a href="https://github.com/hzcht/librewrap">librewrap</a> is designed to try a free pool and then explicitly move to a paid tier with a spending cap. The project documentation describes it as a local OpenAI-compatible gateway distributed as a single Go binary for OpenCode and compatible clients.</p>

<p lang="zh-CN">切换有一个关键边界：项目称故障转移发生在响应首字节之前；首字节之后出现的上游流错误会传给客户端。免费模型清单也是人工维护的快照，并非实时发现。这里介绍的是项目文档中的设计，本站尚未运行验证。</p>

<p lang="en">There is an important boundary to failover: the project says it happens before the first response byte, while upstream stream errors after that point reach the client. Its free-model list is also a manually maintained snapshot, not live discovery. This describes the documented design; we have not run it.</p>
