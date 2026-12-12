---
category: "open-source"
summaryEn: "Parity runs the original SQL Server procedure and the rewritten dbt model on identical inputs. A Unicode fixture in the project demo shows how fixture choice can change the sign-off."
summaryZh: "Parity 用同一批输入运行 SQL Server 存储过程和改写后的 dbt 模型。项目演示里，一组 Unicode 数据改变了验收结论。"
tags: ["sql-server", "dbt", "duckdb", "data-migration"]
titleEn: "A Unicode fixture caught a SQL-to-dbt migration error in Parity"
titleZh: "一组 Unicode 样例查出了 Parity 的 SQL 迁移错误"
editorial: {"score": 79, "tier": "standard", "audience": "adjacent"}
published: "2026-12-12T18:00:37+08:00"
sources: [{"title": "sidbhaumik/parity-migration-agent", "url": "https://github.com/sidbhaumik/parity-migration-agent"}]
---
<p lang="zh-CN">Siddhartha Bhaumik 在 Parity 的 README 里记录了一次 SQL 迁移失败。一个存储过程改写成 dbt 模型后，第一次在 Unicode 样例上比对出了差异，修正后才通过。负责改写的是 Claude，负责判定是否通过的是比对程序。<a href="https://github.com/sidbhaumik/parity-migration-agent">Parity 项目仓库</a></p>

<p lang="en">In the Parity README, Siddhartha Bhaumik documents a stored procedure migration that failed on a Unicode fixture. The rewritten dbt model passed after a repair. Claude does the rewriting, and the comparison code decides whether the result passes. <a href="https://github.com/sidbhaumik/parity-migration-agent">Parity repository</a></p>

<p lang="zh-CN">Parity 把同一批种子数据分别交给 SQL Server 上的原存储过程和 DuckDB 上的 dbt 模型，再逐行核对输出。所有种子集都匹配才标为 VERIFIED。输出有差异时，报告会标为 MISMATCH 并给出差异。需要人工处理时，报告标为 NEEDS_HUMAN，并说明原因。</p>

<p lang="en">Parity feeds the same seed data to the original procedure on SQL Server and the dbt model on DuckDB, then compares their outputs row by row. VERIFIED requires a match on every seed set. MISMATCH comes with the differences, while NEEDS_HUMAN gives the reason for handing the case to a person.</p>

<p lang="zh-CN">要试用这个 MIT 项目，可以先挑输出可直接比较的存储过程，把 Unicode 等边界输入单列为种子集，再按报告里的种子集清单签收。VERIFIED 的范围就是清单所列输入。动态 SQL 和输出之外的副作用目前都不在项目覆盖范围内。以上流程和演示结果来自项目文档。</p>

<p lang="en">For a pilot with this MIT-licensed project, start with a procedure whose outputs can be compared directly. Give Unicode and other edge cases dedicated seed sets, then use the report’s seed list to define what you’re signing off on. VERIFIED covers those inputs. Dynamic SQL and side effects beyond the output are outside the current scope. The workflow and demo result come from the project documentation.</p>
