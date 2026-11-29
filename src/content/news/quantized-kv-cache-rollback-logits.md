---
category: "models"
summaryEn: "A preprint reports six model and codec settings where a prefix-view restore passed current-prefix checks while changing cached history and next-token logits."
summaryZh: "预印本报告，在六组模型与编解码设置中，前缀视图恢复通过了当前前缀检查，但缓存历史和下一步 logits 发生了变化。"
tags: ["kv-cache", "quantization", "inference"]
titleEn: "A KV-cache rollback can match the prefix and still change next-token scores"
titleZh: "KV 缓存回滚后前缀对上了，下一 token 的分数仍可能变"
editorial: {"score": 74, "tier": "standard", "audience": "vertical"}
published: "2026-11-29T22:45:43+08:00"
sources: [{"title": "Testing Quantized KV-Cache Maintenance: Encoding Layout and Historical Restoration", "url": "https://arxiv.org/abs/2611.30720"}]
---
<p lang="zh-CN">量化 KV 缓存恢复后，当前前缀可以通过检查，模型对下一 token 的预测分数却已经变了。预印本作者测试的一种前缀视图扩展，在六组模型与编解码设置中通过了当前前缀检查，但缓存历史和下一步 logits 都发生了变化。<a href="https://arxiv.org/abs/2611.30720">量化 KV 缓存预印本</a></p>

<p lang="en">After restoring a quantized KV cache, a check of the current prefix can pass even though the model's scores for the next token have changed. The preprint authors tested a prefix-view extension that passed current-prefix checks while changing cached history and next-token logits across six model and codec settings. <a href="https://arxiv.org/abs/2611.30720">Quantized KV-cache preprint</a></p>

<p lang="zh-CN">给分支生成或回滚写回归测试时，可以在同一上下文下比较恢复后的下一步 logits 和参照路径的结果。研究中，检查点回滚和稠密缓存回滚在测试条件下都做到了精确恢复。作者没有得到足以估计普遍失败率或回答质量下降的证据，这项发现具体指向恢复测试遗漏的状态差异。</p>

<p lang="en">For a branching or rollback regression test, compare the next-token logits after restoration with those from a reference path using the same context. Checkpoint rollback and dense-cache rollback both restored state exactly in the reported tests. The authors lacked evidence to estimate a general failure rate or decline in answer quality. The finding identifies a state difference that a restoration test can miss.</p>
