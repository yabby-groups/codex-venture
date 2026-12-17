---
category: "open-source"
summaryEn: "Ollama adds three local decision models for scoring or selecting answers, with different input, download-size and platform requirements."
summaryZh: "Ollama 新增三款本地决策模型，可对候选答案做选择或评分；输入类型、下载体积和平台支持各不相同。"
tags: ["ollama", "decision-models", "local-inference"]
titleEn: "Ollama adds local decision models for classifying tickets"
titleZh: "Ollama 支持本地决策模型，可给工单分类答案打分"
editorial: {"score": 72, "tier": "standard", "audience": "core"}
published: "2026-12-18T00:00:18+08:00"
sources: [{"title": "v0.40.23", "url": "https://github.com/ollama/ollama/releases/tag/v0.40.23"}]
---
<p lang="zh-CN">Ollama v0.40.23 加入了对三款本地决策模型的支持，可以把工单是否紧急、应该交给哪个团队之类的问题交给模型，在指定答案中获得选择或分数。发布说明给出的例子包括纯文本模型 Nemotron 3.5 Decision，以及能处理文本和图像的 Clef 2、d3.1-nano。</p>

<p lang="en">Ollama v0.40.23 adds local support for three decision models that can select or score answers to questions such as whether a ticket is urgent or which team should handle it. The release examples include the text-based Nemotron 3.5 Decision and two models that accept text and images, Clef 2 and d3.1-nano.</p>

<p lang="zh-CN">选型时先看输入和下载体积：Nemotron 3.5 Decision 为 7.2 GB，d3.1-nano 为 2.6 GB；Clef 2 默认版本为 35 GB，且此版本中支持 Apple silicon。模型给出的概率或分数适合拿来试验分类流程，但发布说明没有证明它们经过可靠性校准，接入自动处理前仍需用自己的任务数据检验。</p>

<p lang="en">Input requirements and download size offer a starting point for choosing one: Nemotron 3.5 Decision is 7.2 GB, d3.1-nano is 2.6 GB, and the default Clef 2 download is 35 GB. Clef 2 is supported on Apple silicon in this release. The resulting probabilities or scores can help test a classification workflow, but the release notes do not establish that they are calibrated; check them against your own task data before automating decisions.</p>
