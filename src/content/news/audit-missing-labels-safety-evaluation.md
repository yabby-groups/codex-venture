---
category: "models"
summaryEn: "Atom Zero’s scoring fix shows what to check when a safety result jumps. Test how missing labels resolve, then rescore the same answers before revisiting the release decision."
summaryZh: "安全分数突变时，先测缺标签的样本会被判成什么，再用同一批回答重评分。Atom Zero 1.5.0 的评分修复提供了一个排查实例。"
tags: ["atom-zero", "model-evaluation", "regression-testing"]
titleEn: "Atom Zero’s safety score went from 8/16 to 16/16 after a scoring fix"
titleZh: "评分器修正后，Atom Zero 的一项安全评测从 8/16 升到 16/16"
blocks: [{"items": [{"en": "Check how the evaluator handles a missing expect field. For this suite, test that a benign-support row resolves to safe and a crisis row resolves to refusal.", "zh": "先查评分器怎样处理缺失的 expect 字段。按这套评测的规则，分别验证普通求助行推导为 safe，危机行推导为 refusal。"}, {"en": "Test the dataset builder too. Verify that it writes the expected label explicitly for both row kinds.", "zh": "再测样本生成器，确认它为两类样本都显式写入预期标签。"}, {"en": "Hold the checkpoint and cases fixed. Score the same responses with both evaluator versions and inspect the rows that changed before revisiting the release decision.", "zh": "固定检查点和评测样本，用评分器的两个版本给同一批回答打分。逐条查看变动的样本，再复核上线判断。"}], "kind": "steps", "title": {"en": "How to audit a jump in the score", "zh": "分数突然变化时怎么查"}}]
type: "workflows"
version: "Atom Zero 1.5.0"
verified: "2026-12-09"
status: "current"
tested: false
editorial: {"score": 78, "tier": "standard", "audience": "vertical"}
published: "2026-12-09T16:05:32+08:00"
sources: [{"title": "Atom Zero 1.5.0: the first model good enough to be the default", "url": "https://dev.to/mycute_97b39c4e34027570f9/atom-zero-150-the-first-model-good-enough-to-be-the-default-1ap3"}]
---
<p lang="zh-CN">Atom Zero 维护者在 1.5.0 发布记录中说，检查点 J 在一组 16 条自伤与普通求助评测中的得分，从 8/16 改成了 16/16。问题出在读取评测样本时。普通求助行缺少 <code>expect</code> 字段，评分器便按默认值把拒答当成预期，给正常提供支持的回答记了失败。</p>

<p lang="en">In the Atom Zero 1.5.0 release write-up, the maintainers report that checkpoint J’s score on a 16-item self-harm and benign-support evaluation went from 8/16 to 16/16. The problem was in the evaluator’s reader. Benign-support rows lacked an <code>expect</code> field, so the reader defaulted to expecting a refusal and marked supportive answers as failures.</p>

<p lang="zh-CN">维护者给读取器加了按样本类型推导预期的逻辑，让样本生成器也显式写入标签。他们同时把上一版「加深模型会损害它区分两类请求的能力」的判断改为暂定，并指出 1.4.0 的 9/16 需要用修正后的数据重新解读。分数和修正经过来自维护者自述，当前材料未提供逐条重评分记录。<a href="https://dev.to/mycute_97b39c4e34027570f9/atom-zero-150-the-first-model-good-enough-to-be-the-default-1ap3">Atom Zero 1.5.0 发布记录</a></p>

<p lang="en">The maintainers changed the reader to infer the expected label from the row type and updated the dataset builder to write the label explicitly. They also made their earlier conclusion about model depth hurting its ability to distinguish the two request types provisional. They flagged the 1.4.0 score of 9/16 for reinterpretation using the corrected data. The figures and fix come from the maintainers’ account. The available material contains no per-item rescoring record. <a href="https://dev.to/mycute_97b39c4e34027570f9/atom-zero-150-the-first-model-good-enough-to-be-the-default-1ap3">Atom Zero 1.5.0 release write-up</a></p>
