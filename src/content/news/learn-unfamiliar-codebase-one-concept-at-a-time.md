---
category: "coding"
summaryEn: "Borrow an incremental teaching pattern from mentor-me: start with a feature or PR, establish what you know, and control when to dig deeper."
summaryZh: "借鉴 mentor-me 的分段讲解方式：从一个功能或 PR 入手，先确认已有知识，再自行决定何时深入。"
tags: ["coding-agents", "codebase-onboarding", "learning"]
titleEn: "Learn an unfamiliar codebase one concept at a time"
titleZh: "让编码 Agent 一次只讲一个概念，逐步熟悉陌生代码库"
blocks: [{"kind": "notice", "text": {"en": "Expected first response: questions to establish your existing knowledge, followed by the first concept and the relevant code locations. The exact response depends on the agent and the material it can access.", "zh": "预期的首轮输出：先询问你已掌握的知识，再给出第一个概念及相关代码位置。具体输出取决于 Agent 和它能访问的资料。"}, "title": {"en": "What to expect", "zh": "预期输出"}}, {"code": "Help me understand this codebase through the following topic:\n[Enter a feature, branch, or PR]\n\nFirst, ask what I already know about the architecture, business domain, and terminology relevant to this topic. Use my answer to choose where to start.\n\nInvestigate the relevant code and available documentation, Git history, or tickets. Explain one concept at a time, including any business context needed to understand it. For each explanation, list the relevant file paths and code locations so I can check them. Distinguish what the code shows from your inferences, and say when information is unavailable.\n\nAfter each concept, pause and let me choose whether to continue, ask for more detail, change direction, or stop.", "file": "", "kind": "code", "language": "text", "title": {"en": "Reusable prompt", "zh": "可复用提示词"}}]
type: "workflows"
version: "作者于 2026-12-18 公开介绍的工作方式"
verified: "2026-12-19"
status: "current"
tested: false
editorial: {"score": 76, "tier": "standard", "audience": "core"}
published: "2026-12-19T16:00:43+08:00"
sources: [{"title": "I built an AI skill to help me understand a huge codebase, one step at a time", "url": "https://dev.to/lezli01/i-built-an-ai-skill-to-help-me-understand-a-huge-codebase-one-step-at-a-time-56mi"}]
---
<p lang="zh-CN">接手陌生代码库时，可以先挑一个功能、当前分支或 PR，让编码 Agent 每次只解释一个概念。László Szabó 为此设计了 mentor-me：他在加入一个包含 20 多个服务的成熟项目后发现，Agent 的长篇解释经常假定读者已经理解架构和业务术语。</p>

<p lang="en">When you are new to a codebase, start with one feature, the current branch, or a PR, and ask your coding agent to explain one concept at a time. László Szabó designed mentor-me after joining a mature project with more than 20 services and finding that lengthy agent explanations often assumed knowledge of its architecture and business terminology.</p>

<p lang="zh-CN">按作者的介绍，mentor-me 会调查相关代码、文档、Git 历史和可用工单，再逐步组织讲解；它应先确认读者已掌握什么，也要向资深开发者解释业务领域。读者可以决定继续、深入、转向其他问题或停止。作者给出的提问示例包括 <code>/mentor-me the changes on this branch</code> 和 <code>/mentor-me PR 412</code>。这里依据作者的公开介绍，未对该 Skill 进行运行测试。</p>

<p lang="en">According to Szabó, mentor-me examines relevant code, documentation, Git history, and available tickets before building a step-by-step lesson. It is meant to establish what the reader already knows and explain the business domain even to experienced developers. The reader can continue, dig deeper, change direction, or stop. His examples include <code>/mentor-me the changes on this branch</code> and <code>/mentor-me PR 412</code>. This account is based on the author’s public description; we have not run the skill.</p>

<p lang="zh-CN">即使不使用该 Skill，也可以把下方提示词交给能访问项目的编码 Agent：填入一个功能、分支或 PR，并在它询问时说明自己的已有知识。再用它列出的代码位置核对解释；没有权限访问的工单或资料，Agent 无法据此作答。</p>

<p lang="en">You can also give the prompt below to a coding agent with access to your project, without installing the skill. Fill in a feature, branch, or PR, and describe what you already know when asked. Check its explanation against the code locations it lists; the agent cannot draw on tickets or documents it cannot access.</p>
