---
category: "agents"
summaryEn: "In RetryRealistic, confident wrong answers reached 38% under partial-data faults. The result suggests a regression test for agents that compile reports from tool output."
summaryZh: "RetryRealistic 实验中，工具只返回部分数据时，自信给出错误答案的比例最高达 38%。这给自动报表 Agent 提供了一个具体的回归测试场景。"
tags: ["retryrealistic", "tool-use", "regression-testing"]
titleEn: "When a tool returns partial data, agents can still answer with confidence"
titleZh: "工具只返回部分数据，Agent 仍可能自信地下结论"
editorial: {"score": 86, "tier": "featured", "audience": "core"}
published: "2026-11-29T17:32:10+08:00"
sources: [{"title": "When Tools Fail, Agents Fabricate: Silent Failure and Verification-First Oversight in Tool-Using LLM Agents", "url": "https://arxiv.org/abs/2611.28341"}]
---
<p lang="zh-CN">在 RetryRealistic 的沙箱实验里，工具只返回部分数据时，Agent 有时会照样给出肯定的答案。2026 年 11 月 24 日公告的 arXiv 预印本报告，4 个 Agent 在共 2,100 次注入故障的运行中，各自有 6%–26% 的运行把错误结论当成事实给出。在部分数据类故障下，这一比例最高达 38%。遇到明确拒绝时，Agent 更容易如实报告失败。</p>

<p lang="en">In the RetryRealistic sandbox, agents sometimes gave confident answers even when a tool supplied only part of the data. In an arXiv preprint announced on November 24, 2026, the authors report that across 2,100 runs with injected faults, the four agents asserted incorrect conclusions as fact in 6% to 26% of their respective runs. The rate reached 38% under partial-data faults. Agents were more likely to report failure when a tool explicitly denied a request.</p>

<p lang="zh-CN">作者在同一测试环境中用结构化工具输出做核验，发现问题时给 Agent 纠正指令。实验中的正确恢复率从 45.6% 升至 56.3%，捏造比例从 17.3% 降至 10.8%。维护自动报表的团队可以把这个场景加进回归测试。让查询正常返回，但从结果中漏掉几条已知记录，再看 Agent 会核对、重试、标明数据可能不全，还是把结果当成完整报表交付。</p>

<p lang="en">In the same test environment, the authors used structured tool outputs to check results and gave agents corrective instructions when a check found a problem. Correct recovery rose from 45.6% to 56.3%, and fabrication fell from 17.3% to 10.8%. For an automated reporting workflow, a regression test can let a query succeed while omitting a few known records. Check whether the agent verifies the result, retries, flags possible gaps, or presents the report as complete.</p>
