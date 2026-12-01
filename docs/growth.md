# 增长运营

VPS scheduler 每六小时调度 `growth-demand`。采集器复用 robots 检查、HTTP 限流、预算和来源退避。HN Ask 与 Codex GitHub Issues 的问题进入私有卷 `growth/opportunities.json`。重合词组只作为近似去重依据。讨论数量和独立域名是需求代理指标。未测的评分维度用 null 保存。

已有 practices 任务核验候选并安排编辑和独立读者审核。发布任务完成后，verify 核对 Cloudflare 版本与页面，再为文章生成 X、Bluesky 和社区审核记录。分发文件按 URL、标题和摘要的内容指纹去重。分发只生成草稿。

每日 VPS 统计完成后写入 `growth/reports`。报告保留 1、7、28 日窗口和来源覆盖，搜索曝光满 100 且 CTR 低于 2% 的页面进入研究清单。运营人员可在私有卷读取报告和候选。现有 GitHub Analytics Actions 负责私有数据仓库中的同步和周月复盘。

在私有卷 `growth/experiments` 保存实验 JSON。记录需求证据、假设、目标 `route`、发布 SHA、动作、基线、成本、`decision` 和 `observation_dates`。观察日期按 7 日和 28 日窗口的结束日期排列。每日增长报告在到期后读取对应的固定窗口，保留来源覆盖和页面观测，方便观察搜索数据延迟回填。缺项按未知处理。

编辑基线的版本为 1。旧的私有策略可沿用栏目权重和候选上限。模型只可建议这两个字段，审核阈值由版本化基线定义。策略历史记录证据、观察周期和回退值。

来源 API、使用条件和预算见 [免费采集运营说明](free-collection.md)。

## API 成本计算实验

[API 成本计算器](/tools/api-cost/) 的目标是帮助正在选择 AI API 的用户比较相同请求量下两种价格方案。Hacker News 上已有同类工具及用户对成本与能力取舍的讨论，说明存在使用线索，实际搜索量 UNKNOWN。现有编码 Agent 成本文章可作为阅读入口。工具使用手填的官方费率，维护范围为公式、界面与说明。缓存、分档和工具收费由读者另行估算。 [需求线索](https://news.ycombinator.com/item?id=47794057) · [同类工具](https://the-designengineer.com/model-cost-estimator/) · [OpenAI 官方费率](https://openai.com/api/pricing/)

上线动作包括增加首页入口、部署计算器并通过现有 GA4 采集计算与复制事件。事件不含输入、输出或价格。假设是站内入口能让部分用户完成比较。主指标为排除已知测试请求后的已报告计算成功事件，复制为辅助信号。上线前工具事件基线 UNKNOWN。数据留在现有私有统计与增长目录，7 日和 28 日固定窗口用于观察，空结果与隐私阈值需结合覆盖判断。外部渠道如获授权，可使用 utm_source、utm_medium 和 utm_campaign=api_cost_launch 单独归因。
