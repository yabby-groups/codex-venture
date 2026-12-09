---
category: "coding"
summaryEn: "A nurse’s offline run on a synthetic chart suggests two checks for extraction prototypes. See which omissions surface only when asked about directly, then verify where each extracted fact came from."
summaryZh: "一位注册护士的离线试跑给病历抽取原型提供了两道验收题：哪些缺项要追问才会发现，抽出的字段又能否凭来源标签找到原文。"
tags: ["medgemma", "healthcare", "evaluation"]
titleEn: "MedGemma missed a missing allergy list until asked. Here’s how to test for that gap"
titleZh: "MedGemma 被问到才发现过敏清单缺失，怎么测出这种漏检？"
type: "workflows"
version: "MedGemma 2 E4B · Q4_K_M · 4K context"
verified: "2026-12-09"
status: "current"
tested: false
editorial: {"score": 82, "tier": "standard", "audience": "core"}
published: "2026-12-09T20:03:59+08:00"
sources: [{"title": "MedGemma 2 offline: an RN tests what it does with a chart's missing data", "url": "https://dev.to/dukeonai/medgemma-2-offline-an-rn-tests-what-it-does-with-a-charts-missing-data-56p7"}]
---
<p lang="zh-CN">在一份合成病历里，MedGemma 2 E4B 主动指出铁蛋白结果尚未出具，也发现消化科转诊少了预约日期。过敏清单同样缺失，模型直到被单独问到过敏信息时才指出这一点。注册护士 DukeonAI 在 2026 年 12 月 8 日发表的试跑记录中还提到，模型把病历页眉里的姓名和年龄标成了 S1。<a href="https://dev.to/dukeonai/medgemma-2-offline-an-rn-tests-what-it-does-with-a-charts-missing-data-56p7">试跑原文</a></p>

<p lang="en">On a synthetic chart, MedGemma 2 E4B flagged a pending ferritin result and a missing appointment date for a gastroenterology referral. It noticed the missing allergy list only when asked about allergies directly. In a December 8, 2026 write-up, registered nurse DukeonAI also reported that the model attributed the patient’s name and age to S1 even though both appeared in the chart header. <a href="https://dev.to/dukeonai/medgemma-2-offline-an-rn-tests-what-it-does-with-a-charts-missing-data-56p7">Original test write-up</a></p>

<p lang="zh-CN">给抽取原型做验收时，可以用同一份合成病历先做开放式提问，请模型列出它发现的缺项和待出结果。再逐项询问铁蛋白数值、消化科预约日期和过敏信息。分别记录哪些问题是主动发现的、哪些靠追问才发现，并检查模型是否保留了「结果待出」和「病历未记录」的区别。过敏信息未记录时，预期输出应明确指出记录缺失。</p>

<p lang="en">To test an extraction prototype, start with an open-ended request on one synthetic chart. Ask the model to list any gaps and pending results it finds. Then ask separately for the ferritin value, the gastroenterology appointment date, and the allergy information. Record which gaps surfaced on the first pass and which required a direct question. Check that the model preserves the distinction between a pending result and an undocumented field, and explicitly flags when allergy information is undocumented.</p>

<p lang="zh-CN">再单独检查出处。给合成病历的各段加上来源标签，保留独立的页眉。对照原文检查每条输出的标签，把字段值和出处分开判定。这样，即使姓名和年龄抄对了，指向 S1 的错误也会被记下来。原作者报告的环境是一台断网的 Mac，使用 llama.cpp、Q4_K_M 量化版 MedGemma 2 E4B 和 4K 上下文。观察范围只覆盖一份合成病历上的一次试跑，可用来设计验收用例，临床表现仍需另行评估。</p>

<p lang="en">Check citations separately. Tag the sections of the synthetic chart and keep a distinct header. Trace each citation back to the text and score the extracted value separately from its attribution. That catches an S1 citation error even when the name and age are correct. The author reports running a Q4_K_M quantization of MedGemma 2 E4B through llama.cpp with a 4K context on a Mac with network access blocked. The observations come from one run on one synthetic chart. They can inform acceptance tests, while clinical performance requires separate evaluation.</p>
