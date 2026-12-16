---
category: "coding"
summaryEn: "Meesho’s mReview separates broad AI review from a second agent’s evidence check, while reserving higher-risk changes for humans."
summaryZh: "Meesho 的 mReview 先让多个 Agent 广泛寻找问题，再由另一个 Agent 沿调用代码核对证据，并将高风险变更交给人工审查。"
tags: ["code-review", "agents", "codex", "meesho"]
titleEn: "Meesho’s AI code review checks the evidence after raising a flag"
titleZh: "先提出疑点，再沿调用代码核对：Meesho 的 AI 代码审查"
type: "insights"
version: "2026-12-15 customer case study"
verified: "2026-12-17"
status: "current"
tested: false
editorial: {"score": 68, "tier": "standard", "audience": "core"}
published: "2026-12-17T00:00:23+08:00"
sources: [{"title": "How Meesho lets AI clear low-risk pull requests", "url": "https://openai.com/business/customer-stories/meesho-code-review-codex"}]
---
<p lang="zh-CN">Meesho 的代码审查系统 mReview 把寻找问题和核对证据分成两步：先由不同的 AI Agent 检查代码逻辑、安全和性能，即使不确定也可以提出线索；再由另一个 Agent 沿调用代码和相关服务追踪每项发现，检查是否有代码支持。这个设计为担心误报淹没团队的开发者提供了一个具体思路：允许第一轮广泛提疑，再单独核实。</p>

<p lang="en">Meesho’s mReview separates finding potential problems from checking the evidence. Different AI agents first look for logic, security, and performance issues, raising leads even when they are uncertain. Another agent then traces each finding through calling code and related services to check for supporting code. For teams worried about a flood of false positives, the design offers a concrete idea: cast a wide net first, then verify findings separately.</p>

<p lang="zh-CN">据 OpenAI 2026 年 12 月 15 日发布的客户案例，mReview 使用 GPT-6.1 Sol 和 Codex SDK，并将高风险变更交给人工审查。Meesho 还追踪开发者解决审查评论的比例；该公司首席工程师 Vibin Reddy 将其视为工程师是否信任工具的信号。这个比例可以帮助团队观察评论是否被处理，但材料并未证明它等同于误报率或审查质量。</p>

<p lang="en">According to OpenAI’s customer case study published on December 15, 2026, mReview uses GPT-6.1 Sol and the Codex SDK and sends higher-risk changes to human reviewers. Meesho also tracks the proportion of review comments developers resolve, which principal engineer Vibin Reddy treats as a signal of trust in the tool. That proportion can show whether comments are acted on, but the available material does not establish it as a measure of false positives or review quality.</p>
