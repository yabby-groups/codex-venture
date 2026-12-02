---
category: "coding"
summaryEn: "Make a list of what your agent must recover from a failure log, then use it alongside token counts when tuning or replacing your compressor."
summaryZh: "先列出失败日志里必须保留的事实，再把信息保留情况和 token 数一起用来验收裁剪规则。"
tags: ["coding-agents", "context-compression", "logs", "evaluation"]
titleEn: "Before compressing an agent's logs, mark the error it needs"
titleZh: "给 Agent 压缩日志前，先标出不能丢的那条报错"
type: "workflows"
version: "Fact-retention workflow based on the December 1, 2026 TokenSlim author report"
verified: "2026-12-02"
status: "current"
tested: false
editorial: {"score": 81, "tier": "standard", "audience": "core"}
published: "2026-12-02T20:03:00+08:00"
sources: [{"title": "LLM Token Compressor vs Headroom: I Measured Both. Here's What the Numbers Say.", "url": "https://dev.to/kamalmosadegh/llm-token-compressor-vs-headroom-i-measured-both-heres-what-the-numbers-say-3haj"}]
---
<p lang="zh-CN">裁剪一段失败日志之前，先记下 Agent 排查时必须拿到的事实。比如哪条测试失败、第一条指向原因的报错是什么，以及哪个 trace ID 能关联到同一次请求。如果压缩结果只留下「测试失败」，再短也会让下一步排查缺少依据。</p>

<p lang="en">Before trimming a failure log, write down what the agent needs to investigate. That might be the failing test, the first error that points to a cause, and the trace ID that ties it to the same request. A compact result that keeps only “test failed” leaves the agent with little to investigate.</p>

<p lang="zh-CN">TokenSlim 作者 Kamal Mosadegh 用预先选定的事实检查压缩结果。他描述的一个样例是 17 条消息的编码会话，其中有测试日志、API 返回和一次重复读文件。可以把这个验收办法用在自己的日志上。先保存原文和必留事实，再比较不同裁剪规则。对测试名和 trace ID 要求精确匹配。对错误原因还要核对语义，以及它是否仍对应正确的测试或请求。</p>

<p lang="en">TokenSlim author Kamal Mosadegh checks compressed output against facts chosen in advance. One example he describes is a 17-message coding session containing a test log, an API response, and a repeated file read. Apply the same check to your logs by saving the original and listing the required facts before comparing trimming rules. Match test names and trace IDs exactly. For the cause of the error, check the meaning and confirm it is still attached to the right test or request.</p>

<p lang="zh-CN">用同一个分词器计算压缩前后的 token 数，并记录每条必留事实是否保留。先淘汰漏掉必留信息的设置，再从通过的设置里比较 token 数。如果裁剪总把开头的报错删掉，就调整规则保留那一段，用同一组样例重跑。这个检查衡量的是样例里关键信息的保留情况和文本长度。</p>

<p lang="en">Use the same tokenizer to count tokens before and after compression, and record whether each required fact survived. Filter out settings that lose required details, then compare token counts among those that pass. If trimming keeps dropping an error near the top, change the rule to retain that section and rerun the same examples. The check measures fact retention and text length on the cases you chose.</p>
