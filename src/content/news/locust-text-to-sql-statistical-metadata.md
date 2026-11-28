---
category: "coding"
summaryEn: "LOCuST pairs more than 2,000 official statistics tables with metadata to test whether text-to-SQL systems can select the right tables, codes, and units."
summaryZh: "LOCuST 将两千余张官方统计表与元数据配对，考查自然语言转 SQL 的系统能否选对表、代码和单位。"
tags: ["text-to-sql", "official-statistics", "benchmarks"]
titleEn: "The SQL runs. Did it use the right statistical code and unit?"
titleZh: "SQL 跑通了，统计代码和单位选对了吗？"
editorial: {"score": 79, "tier": "standard", "audience": "core"}
published: "2026-11-29T05:15:55+08:00"
sources: [{"title": "A Text-to-SQL Benchmark for Official Statistics", "url": "https://arxiv.org/abs/2611.32646"}]
---
<p lang="zh-CN">统计问答系统生成的 SQL 可以顺利跑完，却因为用了错误的地区代码或单位而答错。11 月 25 日公布的 LOCuST 预印本把荷兰统计局两千余张英语和荷兰语统计表与语义知识图谱配对。图谱记录了表、指标和维度代码的标签、定义、层级及单位，为系统选表和理解编码提供查询所需的元数据。</p>

<p lang="en">A statistical QA system can generate SQL that runs successfully and still give the wrong answer by using the wrong region code or unit. The LOCuST preprint, announced November 25, pairs more than 2,000 English and Dutch statistical tables from Statistics Netherlands with a semantic knowledge graph. The graph records labels, definitions, hierarchies, and units for tables, measures, and dimension codes, giving a system the metadata it needs to select tables and interpret codes.</p>

<p lang="zh-CN">专家标注的问题覆盖直接取值、求和、比例计算和表连接。给自己的统计目录做验收时，可以借用这个设计，每道题同时记录预期的表、维度代码、单位和聚合方式。比如问某地区占全国的比例，除了检查 SQL 有没有返回一行，还可以检查分母是否确实对应全国，以及两边的统计口径和单位是否一致。</p>

<p lang="en">Expert-annotated questions cover direct lookups, sums, proportions, and joins. For an acceptance test on your own catalog, record the expected table, dimension codes, units, and aggregation for each question. If a user asks for a region’s share of the national total, check that the denominator actually covers the whole country and that both figures use the same statistical definitions and units.</p>
