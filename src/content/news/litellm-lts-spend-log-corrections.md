---
category: "open-source"
summaryEn: "LiteLLM 1.108.30 LTS fixes zero-dollar entries for Discovery Engine rank and Lyria and improves Fireworks cost attribution. Those are the paths to check in pre-upgrade logs."
summaryZh: "LiteLLM 1.108.30 LTS 修正了 Discovery Engine rank 和 Lyria 的零支出记录，也补准了 Fireworks 的费用归属。历史对账可从这几类调用查起。"
tags: ["litellm", "lts", "cost-tracking"]
titleEn: "Which $0 spend entries to recheck after LiteLLM’s LTS patch"
titleZh: "LiteLLM LTS 修正费用日志，哪些 0 美元记录该重查？"
editorial: {"score": 72, "tier": "standard", "audience": "vertical"}
published: "2026-12-11T12:00:17+08:00"
sources: [{"title": "1.108.30 (LTS)", "url": "https://github.com/BerriAI/litellm/releases/tag/v1.108.30"}]
---
<p lang="zh-CN">LiteLLM 于 2026 年 12 月 11 日发布 v1.108.30 LTS，修正了几类透传调用在代理日志里被记为 0 美元的问题。受影响的路径包括 Vertex AI Discovery Engine 的 rank 请求，以及 Lyria 的 generateContent 和 Interactions 请求。这个版本也修正了 Fireworks 路由的费用日志，现在会记录实际提供服务的模型及 Fireworks 报告的费用。<a href="https://github.com/BerriAI/litellm/releases/tag/v1.108.30">LiteLLM 发布说明</a></p>

<p lang="en">LiteLLM released v1.108.30 LTS on December 11, 2026, fixing several pass-through paths that logged $0 in proxy spend. They include Vertex AI Discovery Engine rank requests and Lyria requests through generateContent and Interactions. The patch also updates Fireworks routing logs to record the model that served the request and the cost reported by Fireworks. <a href="https://github.com/BerriAI/litellm/releases/tag/v1.108.30">LiteLLM release notes</a></p>

<p lang="zh-CN">做历史对账时，先筛出升级前的 Discovery Engine rank 和 Lyria 调用，再用同一时段的供应商用量或账单核对代理日志里的零支出。Fireworks 则单独抽查标成 auto 的记录，核实实际服务模型和费用归属。若用 pip 部署代理，升级时按发布说明带上 proxy 扩展依赖，以安装启动所需的 meteorjson。</p>

<p lang="en">For reconciliation, pull the pre-upgrade Discovery Engine rank and Lyria calls and check the zero-dollar proxy entries against provider usage or billing for the same period. Review Fireworks entries labeled auto separately to confirm which model served the requests and where the cost belongs. If you deploy the proxy with pip, include the proxy extra on upgrade so it installs meteorjson, which the proxy needs to start.</p>
