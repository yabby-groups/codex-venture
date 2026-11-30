---
category: "models"
summaryEn: "SignalCount uses past LLM judgments to estimate how many records match a new text criterion, giving users a way to decide whether to run a full classification job."
summaryZh: "SignalCount 用历史大模型判定估算有多少条记录符合新的文本条件，帮助用户决定是否启动全量分类。"
tags: ["signalcount", "approximate-query-processing", "llm-classification"]
titleEn: "SignalCount estimates text matches before you run the full batch"
titleZh: "SignalCount 先估算文本命中数，再决定是否跑全量判定"
editorial: {"score": 80, "tier": "standard", "audience": "core"}
published: "2026-11-30T13:45:27+08:00"
sources: [{"title": "SignalCount: Approximate Counts with Structured and Semantic Predicates in Seconds", "url": "https://arxiv.org/abs/2611.30779"}]
---
<p lang="zh-CN">在客服工单里按产品和日期筛完一轮后，用户可能还想知道有多少人是因为续费涨价才取消。SignalCount 给这类新输入的文本条件返回一个估计数量和一个 90% 区间。用户可以据此决定是否值得启动逐条判定，拿到完整的匹配名单。</p>

<p lang="en">After filtering support tickets by product and date, a user might want to know how many customers canceled because their renewal price went up. SignalCount returns an estimated count and a 90% interval for a newly entered text criterion like this. Users can use that preview to decide whether it’s worth judging each record to get the full list of matches.</p>

<p lang="zh-CN">Matteo Agius-D'Arrigo、Zachary Zelner、Harrison Ju 和 Rushab Munot 在 11 月 23 日提交的预印本中描述了一个多租户生产部署。系统用生产环境中大模型留下的判定日志，离线校准已有的快速分类器。查询时，系统精确统计符合结构化条件的记录数，同时从中均匀抽取最多 1,000 条，再把样本的平均校准命中概率乘以记录总数。区间同时考虑抽样误差和分类器的校准误差，整个查询过程无需调用负责逐条判定的大模型。要复用这套设计，团队需要已有的快速分类器和可用于校准的判定日志。<a href="https://arxiv.org/abs/2611.30779">arXiv 预印本</a></p>

<p lang="en">In a preprint submitted November 23, Matteo Agius-D'Arrigo, Zachary Zelner, Harrison Ju, and Rushab Munot describe a multi-tenant production deployment. SignalCount uses logged decisions from the production LLM to calibrate an existing fast classifier offline. At query time, it counts the records that pass the structured filters exactly, draws a uniform sample of up to 1,000 records, and multiplies the sample’s mean calibrated match probability by the exact count. The interval accounts for sampling and calibration error, and the query runs without calling the LLM judge. Teams adopting the design need a fast classifier and a log of past decisions to calibrate it. <a href="https://arxiv.org/abs/2611.30779">arXiv preprint</a></p>
