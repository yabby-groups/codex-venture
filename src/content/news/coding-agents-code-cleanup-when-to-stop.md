---
category: "models"
summaryEn: "A Python cleanup benchmark found that extra deletions could be useful or break public APIs, even in patches that passed its safety gate."
summaryZh: "一项 Python 清理基准发现，即使补丁通过安全检查，额外删除也可能是有益清理，也可能破坏公开 API。"
tags: ["coding-agents", "python", "benchmarks"]
titleEn: "When a coding agent cleans up, knowing when to stop matters"
titleZh: "让编码代理清理代码，难处也是知道何时停手"
type: "insights"
version: "RepoDiet, arXiv:2612.39207v1"
verified: "2026-12-29"
status: "current"
tested: false
editorial: {"score": 69, "tier": "standard", "audience": "core"}
published: "2026-12-29T04:04:08+08:00"
sources: [{"title": "Coding Agents Can Write Code. Can They Delete It?", "url": "https://arxiv.org/abs/2612.39207"}]
---
<p lang="zh-CN">让编码代理“清理无用代码”时，找到该删的内容只是第一步：额外删除有时是合理清理，也可能破坏仓库外用户依赖的公开 API。Bowen Qin 和 Yi Xie 在论文中用 Python 仓库的历史清理构建 RepoDiet 基准，考察代理面对宽泛清理请求时如何自行决定删除范围。</p>

<p lang="en">Finding code to delete is only part of a cleanup agent’s job. Additional deletions can be useful, but they can also break public APIs used outside the repository. In their paper, Bowen Qin and Yi Xie introduce RepoDiet, a benchmark based on historical cleanups in Python repositories that asks agents to decide what to remove from a broad cleanup request.</p>

<p lang="zh-CN">作者报告，56.8% 的首轮补丁删除了全部指定目标；在同时通过安全检查的补丁中，81.6% 含有被评分器标记为超出范围的额外删除。另一次审计发现，这些额外改动既包括合理清理，也包括破坏公开 API 的删除。因此，审查此类补丁时，即使检查通过，也值得逐项查看额外删除，特别是公开接口及其可能的仓库外使用者。这些比例只适用于该基准及其评分方法。</p>

<p lang="en">The authors report that 56.8% of first-round patches removed every required target. Among patches that also passed the safety gate, 81.6% included additional deletions flagged as excess by the scorer. A separate audit found both legitimate cleanups and deletions that broke public APIs. When reviewing such patches, inspect additional deletions individually, especially public interfaces and potential users outside the repository, even if checks pass. The percentages apply to this benchmark and its scoring method.</p>
