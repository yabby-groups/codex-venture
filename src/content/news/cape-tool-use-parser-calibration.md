---
category: "agents"
summaryEn: "CAPE interleaves parser checks with policy search. On the authors’ CSV and JSON workflows, it found the independently computed optimum in 502 of 504 runs and cut compilation time by 22.0% versus upfront calibration and exact search."
summaryZh: "CAPE 把解析配置验证穿插到策略搜索中。在作者的 CSV 和 JSON 工作流上，它有 502 次达到独立算出的最优结果，共编译 504 次，耗时比预先全量校准的精确搜索少 22.0%。"
tags: ["tool-use", "data-import", "agents"]
titleEn: "CAPE tests the parser settings that could change an agent’s next call"
titleZh: "Agent 导入失败时，CAPE 优先验证会改变下一次调用的解析设置"
editorial: {"score": 77, "tier": "standard", "audience": "core"}
published: "2026-11-29T04:02:12+08:00"
sources: [{"title": "CAPE: Coordinating Calibration and Search for Tool-Use Policies", "url": "https://arxiv.org/abs/2611.31938"}]
---
<p lang="zh-CN">Agent 选对了导入工具，调用仍可能因为接收端的日期格式、分隔符或记录布局而失败。CAPE 预印本 v1 的作者提出一种无需训练的策略编译方法，交替验证候选调用在不同解析配置下的效果，并搜索更好的调用策略。当一个调用在所有可能走到这一步的配置上都有了已知结果，它就可以进入可执行策略。编译过程中，当前策略始终可执行，最终策略仍能完成初始策略已覆盖的配置。</p>

<p lang="en">An agent can choose the right import tool and still fail because the receiving tool expects a different date format, delimiter, or record layout. In v1 of the CAPE preprint, the authors propose a training-free policy compiler that alternates between testing candidate calls under different parser configurations and searching for a better policy. A call can enter the executable policy once its effects are known for every configuration that can reach it. A runnable policy remains available throughout compilation, and the final policy preserves the configurations the initial policy could complete.</p>

<p lang="zh-CN">在由 64 个请求构建的 CSV 和 JSON 工作流上，CAPE 在 504 次编译中有 502 次达到独立算出的最优结果，编译耗时比先做全量校准的精确搜索少 22.0%。这个数字衡量的是生成策略的时间。排查导入故障时可以借用同样的顺序：保留已成功的调用，再用小样本优先验证那些会改变下一步调用的格式差异。</p>

<p lang="en">On CSV and JSON workflows built from 64 requests, CAPE reached the independently computed optimum in 502 of 504 compilations and took 22.0% less compilation time than exact search with upfront calibration. That figure measures the time to build the policy. For import failures, the same ordering offers a practical diagnostic: keep the calls that already work, then use small samples to test the format differences that would change the next call.</p>
