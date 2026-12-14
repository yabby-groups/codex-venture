---
category: "models"
summaryEn: "A Qwen3-14B study found a large gap between answer correctness and citation traceability in one tested configuration, and proposes resolving source metadata in software."
summaryZh: "一项 Qwen3-14B 研究发现，某个测试配置的答案正确率与引用追溯成功率差距很大，并提出让软件解析来源信息。"
tags: ["rag", "citations", "research"]
titleEn: "A RAG system can answer correctly while its citations fail"
titleZh: "RAG 答对了，引用却未必能用"
editorial: {"score": 78, "tier": "standard", "audience": "core"}
published: "2026-12-14T18:00:49+08:00"
sources: [{"title": "Disentangling Answer Correctness and Evidence Provenance in Retrieval-Augmented Generation for Engineering Standards", "url": "https://arxiv.org/abs/2612.17422"}]
---
<p lang="zh-CN">检索增强生成（RAG）系统答对问题，并不保证软件能解析它给出的引用。一项针对工程标准问答的论文报告：在启用检索的两组 Qwen3-14B 配置中，严格答案正确率分别为 83% 和 80%，端到端追溯成功率却分别为 90% 和 4%。后者使用了特定的历史领域监督微调配置；作者将主要问题归因于它不稳定地遵守结构化引用协议，产生缺失、无效或无法确定性解析的引用 ID。</p>

<p lang="en">A correct answer from a retrieval-augmented generation (RAG) system does not guarantee that software can resolve its citations. In a paper on engineering-standards question answering, the authors report strict answer correctness of 83% and 80% for two retrieval-enabled Qwen3-14B configurations, while end-to-end traceability success was 90% and 4%, respectively. The latter used a particular historical domain-supervised fine-tuned configuration; the authors attribute its main failure to inconsistent compliance with the structured citation protocol, producing missing, invalid, or deterministically unresolvable citation IDs.</p>

<p lang="zh-CN">作者建议把检查拆成三层：证据是否可用、答案是否正确、来源信息是否完整可解析。论文还提出一种确定性设计：模型只返回答案和当前证据包内的局部引用 ID，正式来源信息由软件根据 ID 解析。这是针对所测配置和固定评估协议的设计思路，实验差距不能视为所有微调模型的通用表现。</p>

<p lang="en">The authors propose checking three layers separately: evidence availability, answer correctness, and provenance integrity. Their deterministic design has the model return only an answer and local citation IDs from the current evidence package; software then resolves those IDs to formal source information. This is a design response to the tested configurations and frozen evaluation protocol, and the observed gap should not be generalized to every fine-tuned model.</p>
