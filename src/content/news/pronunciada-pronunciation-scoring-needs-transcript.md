---
category: "audio"
summaryEn: "A small pronunciation-scoring model could fit read-aloud exercises, but it needs a transcript and its learner evaluations cover only six languages."
summaryZh: "这个小型发音评分模型适合考虑用于跟读练习，但它需要逐字稿，学习者基准也只覆盖六种语言。"
tags: ["pronunciation", "speech", "open-source"]
titleEn: "Pronunciada scores pronunciation, but needs a transcript"
titleZh: "Pronunciada 给发音打分，需要先提供逐字稿"
type: "insights"
version: "README verified 2026-12-30"
verified: "2026-12-30"
status: "current"
tested: false
editorial: {"score": 72, "tier": "standard", "audience": "core"}
published: "2026-12-30T16:05:39+08:00"
sources: [{"title": "Show HN: Pronunciada, offline pronunciation scoring in 31 MB (35 languages)", "url": "https://github.com/moglearn/pronunciada"}]
---
<p lang="zh-CN">给跟读练习评分时，Pronunciada 有一个关键前提：它需要录音对应的逐字稿。项目 README 称，其发音评分模型为 31 MB；对于自由讲话，开发者需要先另行转写，再提供文本进行评分。</p>

<p lang="en">Pronunciada has a key requirement for scoring a read-aloud exercise: it needs a transcript of the recording. The project README describes a 31 MB pronunciation-scoring model; for unscripted speech, developers must first obtain a transcript and supply it for scoring.</p>

<p lang="zh-CN">语言覆盖也不等于评测覆盖。README 称，学习者基准只覆盖六种语言；日语、韩语、葡萄牙语和俄语使用改动后的提示词及志愿者评分录音测试，其余 25 种基于拼写规则处理的语言只在母语者身上测试。俄语是十种拥有专用模型的语言中表现最弱的：在改动提示词的测试中，四分之一被改变发音的词仍获得高于 0.6 的分数。如果目标是特定语言的学习者练习，这些限制值得在集成前单独验证。以上判断基于<a href="https://github.com/moglearn/pronunciada">项目资料</a>，编辑部未运行测试。</p>

<p lang="en">Language coverage is not the same as evaluation coverage. The README says learner benchmarks cover only six languages. Japanese, Korean, Portuguese and Russian were tested with altered prompts and volunteer-rated recordings; the other 25 languages, handled using spelling rules, were tested only on native speakers. Russian was the weakest of the ten languages with dedicated models: in the altered-prompt test, one in four words with a changed sound still scored above 0.6. Developers building exercises for learners in a particular language should validate that use case themselves before integration. This assessment is based on the <a href="https://github.com/moglearn/pronunciada">project documentation</a>; we did not run the tests.</p>
