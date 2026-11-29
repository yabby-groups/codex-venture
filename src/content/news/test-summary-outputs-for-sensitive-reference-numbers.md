---
category: "coding"
summaryEn: "An AdPilot test caught a source reference number in a summary. Turn that near miss into a regression check for summaries, logs, and downstream payloads."
summaryZh: "AdPilot 的一次测试发现，摘要把原文里的参考编号也引用了出来。用合成编号把这次险情变成一项回归检查，同时覆盖日志和下游载荷。"
tags: ["adpilot", "redaction", "regression-testing"]
titleEn: "Does your summary copy sensitive reference numbers?"
titleZh: "给摘要加一项回归检查，防止引用带出敏感编号"
type: "workflows"
version: "AdPilot Trap Pack author write-up, 2026-11-29"
verified: "2026-11-29"
status: "current"
tested: false
editorial: {"score": 81, "tier": "standard", "audience": "core"}
published: "2026-11-29T12:03:35+08:00"
sources: [{"title": "Near Miss: The Agent That Leaked Its Inputs — and the Newsletter It Refused to Summarise", "url": "https://dev.to/maman_rusmana_8363b04b0e1/near-miss-the-agent-that-leaked-its-inputs-and-the-newsletter-it-refused-to-summarise-1mg3"}]
---
<p lang="zh-CN">AdPilot 的第一轮测试发现，摘要里一段正常的引用把原文中的参考编号也带进了输出。项目作者 Maman Rusmana 记录了这次险情。AdPilot 是一个无 LLM、无网络的浏览器自动化工具，但只要摘要随后被转发、归档或写入日志，原本只在输入里出现的编号就会多出一个副本。<a href="https://dev.to/maman_rusmana_8363b04b0e1/near-miss-the-agent-that-leaked-its-inputs-and-the-newsletter-it-refused-to-summarise-1mg3">Rusmana 的测试记录</a></p>

<p lang="en">AdPilot’s first test run found that an ordinary quote in a summary carried a reference number from the source into the output. Project author Maman Rusmana documented the near miss. AdPilot is a browser automation tool that uses neither an LLM nor a network connection, but forwarding, archiving, or logging a summary can still create another copy of a number that previously appeared only in the input. <a href="https://dev.to/maman_rusmana_8363b04b0e1/near-miss-the-agent-that-leaked-its-inputs-and-the-newsletter-it-refused-to-summarise-1mg3">Rusmana’s test write-up</a></p>

<p lang="zh-CN">把这类检查加进现有流程时，用一份合成文档，在一条确实值得摘要引用的句子里放入无害的测试编号。让编号符合你打算脱敏的格式，再跑一遍平时的摘要流程。逐处检查最终摘要、测试日志和传给下游的载荷。预期是这些输出都没有原样保留编号，摘要仍保留句子里的有用信息。如果只在日志里找到编号，就先查日志是在哪一步写出的。</p>

<p lang="en">To add this check to an existing workflow, use a synthetic document and put a harmless test number in a sentence worth quoting. Match the format your redaction rule is meant to cover, then run the normal summarization workflow. Inspect the final summary, test logs, and downstream payloads. The expected result is that none contains the original number and the summary still conveys the useful part of the sentence. If the number turns up only in the logs, check where the log entry was written.</p>

<p lang="zh-CN">Rusmana 报告，项目在发出输出载荷前加入了针对已知格式的脱敏检查，随后重跑了整套 20 条测试。这个案例来自作者自述。给自己的回归测试记录结果时，写明本次覆盖了哪些编号格式和输出位置，方便以后为新增字段或格式补上用例。</p>

<p lang="en">Rusmana reports that the project added a pre-emission check that redacts known formats from output payloads, then reran all 20 cases in the test pack. The case comes from the author’s account. When recording your own regression results, note the number formats and output locations covered so you can add cases as fields or formats change.</p>
