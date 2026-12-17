---
category: "coding"
summaryEn: "A run identifier and a database count can expose a bulk write that only appeared to succeed. Stable join keys help catch a different source of missing links."
summaryZh: "给每次运行加标识，再从数据库独立计数，可以发现表面成功的批量写入；稳定连接键则有助于找回未关联的记录。"
tags: ["ai-agents", "databases", "data-pipelines"]
titleEn: "Check the database after an agent says the write succeeded"
titleZh: "Agent 说写入成功后，再让数据库数一遍"
blocks: [{"kind": "notice", "text": {"en": "Replace prospects and run_id with your table and run identifier. Use the same run identifier for every row in this write, and query the database after the write finishes.", "zh": "将 prospects 和 run_id 替换为自己的表名和运行标识。此次写入的每一行都使用同一个运行标识，并在写入结束后查询数据库。"}, "title": {"en": "Before running the query", "zh": "查询前"}}, {"code": "SELECT COUNT(*) AS stored\nFROM prospects\nWHERE run_id = 'attendees-01';", "file": "", "kind": "code", "language": "text", "title": {"en": "Count rows stored for one run", "zh": "统计单次运行存入的行数"}}]
type: "workflows"
version: "2026-12-16 documentation"
verified: "2026-12-17"
status: "current"
tested: false
editorial: {"score": 75, "tier": "standard", "audience": "core"}
published: "2026-12-17T16:07:56+08:00"
sources: [{"title": "Five checks for an AI agent pipeline that writes to your database", "url": "https://dev.to/onegtmlab_gtm/five-checks-for-an-ai-agent-pipeline-that-writes-to-your-database-eck"}]
---
<p lang="zh-CN">编码 Agent 说批量写入完成后，可以让数据库再回答一次：这一轮实际存下了多少行？Jainendra Ojha 在<a href="https://dev.to/onegtmlab_gtm/five-checks-for-an-ai-agent-pipeline-that-writes-to-your-database-eck">他的文章</a>中回忆，一次脚本报告保存了 413 行，实际上全部写入失败；成功消息来自脚本，而不是数据库的写入结果。</p>

<p lang="en">After a coding agent reports that a bulk write is complete, ask the database a separate question: how many rows did this run actually store? In <a href="https://dev.to/onegtmlab_gtm/five-checks-for-an-ai-agent-pipeline-that-writes-to-your-database-eck">his article</a>, Jainendra Ojha recalls a script reporting 413 rows saved when every insert had failed. The success message came from the script, not from the database’s write results.</p>

<p lang="zh-CN">Ojha 建议为每次运行分配一个 <code>run_id</code>，写入结束后执行下方查询，再把返回的 <code>stored</code> 数量与预期写入的列表长度比较。数量一致时，这项计数检查通过；不一致时，让脚本以错误状态退出，而不是报告成功。计数能发现数量不符，但仍需另行检查记录内容是否正确。</p>

<p lang="en">Ojha recommends assigning each run a <code>run_id</code>, running the query below after the write, and comparing the returned <code>stored</code> count with the length of the intended input list. If the counts match, the count check passes; if they differ, the script should exit with an error instead of reporting success. A count can reveal a mismatch, though the contents still need separate checks.</p>

<p lang="zh-CN">他还建议每批写入不超过 25 行，以便缩小坏记录影响的范围。关联来源记录时也要检查键的选择：Ojha 称，约 15% 的付费资料抓取结果因网址是否包含国家子域名不同，未能与原始行关联。他建议在两边提取能识别对象的稳定路径键再做连接；使用前需要确认该键在自己的数据中确实唯一，并检查仍未匹配的记录。</p>

<p lang="en">He also recommends batches of no more than 25 rows to limit the impact of a bad record. The join key deserves a check too: Ojha says about 15% of paid profile scrapes failed to link back to their source rows because one URL included a country subdomain and the other did not. He suggests extracting a stable identifying path key on both sides before joining. First check that the key is actually unique in your data, and inspect records that remain unmatched.</p>
