---
category: "coding"
summaryEn: "A read-only search can expose missing prices, paid issues and crowded bounties before a coding agent starts work."
summaryZh: "先用只读搜索核对报价、支付状态和竞争情况，再决定是否让编码代理接手悬赏。"
tags: ["coding-agents", "open-source", "workflows"]
titleEn: "Screen open-source bounties before your agent writes code"
titleZh: "让代理写代码前，先筛一遍开源悬赏"
blocks: [{"kind": "notice", "text": {"en": "The source describes the search but does not provide the complete script. The prompt below is a suggested workflow, not a reproduction of the author’s tool.", "zh": "原文描述了搜索方法，但未提供完整脚本。以下指令是根据描述整理的建议流程，并非作者工具的复现。"}, "title": {"en": "About this prompt", "zh": "指令说明"}}, {"kind": "notice", "text": {"en": "Search GitHub for open issues carrying Algora’s 💎 Bounty label. Review up to two pages of 100 results each. For each candidate, report the issue link, repository purpose, whether a price can be found, whether it carries the 💰 Rewarded label, the apparent work required, and the number of comments. Flag repositories that appear to be spam, farms, agent playgrounds, or otherwise warrant closer review; explain the evidence and leave uncertain cases for a human to check. Group the results into candidates for review and issues to exclude or investigate. Summarize the counts and identify missing information. Use read-only operations: do not modify any repository, write code, or open a pull request. Stop after presenting the list for human review.", "zh": "搜索 GitHub 上带 Algora「💎 Bounty」标签的开放 issue，最多查看两页、每页 100 条。逐项列出 issue 链接、仓库用途、能否找到悬赏金额、是否带「💰 Rewarded」标签、初步判断的工作量和评论数。标出疑似垃圾仓库、刷量仓库、代理试玩仓库或其他需要进一步核查的项目，说明依据；无法确定的交由人工核实。将结果分为可供审查的候选，以及应排除或需要调查的 issue；汇总各类数量并指出缺失信息。只执行只读操作：不要修改任何仓库、编写代码或开启拉取请求。输出清单后停止，等待人工审查。"}, "title": {"en": "Copyable agent instruction", "zh": "可复制的代理指令"}}]
type: "workflows"
version: "基于 Christian Anderson 对一次 200 条 issue 筛选的公开记录"
verified: "2026-12-23"
status: "current"
tested: false
editorial: {"score": 76, "tier": "standard", "audience": "core"}
published: "2026-12-23T20:05:56+08:00"
sources: [{"title": "OSS bounty hunting with an AI agent: 200 issues, 5 priced, one honeypot", "url": "https://dev.to/iam-tech/oss-bounty-hunting-with-an-ai-agent-200-issues-5-priced-one-honeypot-5g5i"}]
---
<p lang="zh-CN">让编码代理接手开源悬赏前，可以先让它只读搜索并整理候选，再由人决定是否动手。Christian Anderson 在<a href="https://dev.to/iam-tech/oss-bounty-hunting-with-an-ai-agent-200-issues-5-priced-one-honeypot-5g5i">自己的记录</a>中描述了这样的筛选：代理通过 gh CLI 搜索带 Algora 悬赏标签的开放 issue，输出清单，没有写代码或开启拉取请求。</p>

<p lang="en">Before assigning an open-source bounty to a coding agent, have it search and organize candidates in read-only mode, then decide whether any are worth pursuing. In <a href="https://dev.to/iam-tech/oss-bounty-hunting-with-an-ai-agent-200-issues-5-priced-one-honeypot-5g5i">his account</a>, Christian Anderson describes using the gh CLI to search open issues carrying Algora’s bounty label. The agent printed a list without writing code or opening pull requests.</p>

<p lang="zh-CN">筛选时先核对悬赏是否已支付、能否找到明确金额，再看仓库用途、任务工作量和评论中的竞争情况。Anderson 报告，在两页共 200 条结果中，161 条找不到价格，只有 5 条有明确金额；其中一个 50 美元的 README 拼写修复已有 92 条评论。这些数字只反映他的一次搜索，不能代表整个悬赏市场。</p>

<p lang="en">Check whether a bounty has already been paid and whether its amount is stated. Then inspect the repository’s purpose, the work required and the competition visible in the comments. Anderson reports that, across two pages totaling 200 results, he could find no price for 161 issues and only five had a stated amount; one $50 README typo fix already had 92 comments. Those figures describe one search, not the bounty market as a whole.</p>
