---
category: "models"
summaryEn: "A ViQuAE study suggests a quick diagnostic for visual question answering. Supply a verified name and see whether the factual answer changes."
summaryZh: "一项 ViQuAE 研究给出了一个简单的排查办法。补上核实过的名字，看看视觉模型的事实回答是否随之纠正。"
tags: ["vision-language-models", "visual-question-answering", "evaluation"]
titleEn: "When a vision model names the wrong object, try giving it the right name"
titleZh: "视觉模型认错了对象？补上核实过的名字再问一次"
editorial: {"score": 84, "tier": "standard", "audience": "core"}
published: "2026-11-30T13:05:29+08:00"
sources: [{"title": "Find the Clue, Not the Scene: Rethinking Reasoning for Entity Recognition in Vision-Language Models", "url": "https://arxiv.org/abs/2611.34681"}]
---
<p lang="zh-CN">视觉模型把照片里的建筑认错了，再让它多想一遍之前，可以先用已经核实的名字重问原问题。Kyungmin Min、Soyeon Kim、Junseok Kim 和 Kyomin Jung 在 2026 年 11 月 25 日提交的预印本中报告，在 ViQuAE 知识型视觉问答基准上，四个模型的错误中有 76.3% 源自实体误认。在问题中给出实体名后，这类错误有 84.9% 得到纠正。</p>

<p lang="en">When a vision model misidentifies a building in a photo, try asking the original question again with the verified name before asking the model to think longer. In a preprint submitted on November 25, 2026, Kyungmin Min, Soyeon Kim, Junseok Kim, and Kyomin Jung report that mistaken identities accounted for 76.3% of errors across four models on ViQuAE, a benchmark for knowledge-based visual question answering. Giving the model the entity’s name in the question corrected 84.9% of those errors.</p>

<p lang="zh-CN">排查时，第一轮请模型明确写出它认出了谁或什么。第二轮保持原问题不变，只补上核实过的名称。如果答案随之纠正，身份识别很可能是这一题的主要障碍。如果答案仍然有误，就继续查它给出的事实。论文里的两个比例只适用于所测模型和基准，实际排查仍要独立核对名称与答案。</p>

<p lang="en">First ask the model to state whom or what it recognized. Then keep the original question intact and add only the verified name. If the answer improves, identification was likely the main stumbling block. If the answer is still wrong, check the facts it provides. The two percentages describe the models and benchmark in the paper. Verify both the name and the answer when using the check yourself.</p>
