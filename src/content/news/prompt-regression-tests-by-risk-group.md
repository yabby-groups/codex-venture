---
category: "coding"
summaryEn: "A prompt can score better overall while failing a critical category. Compare versions by risk group, then inspect regressions before release."
summaryZh: "提示词总分提高，也可能让关键场景退步。按风险分组比较新旧版本，再检查退步题，有助于决定是否上线。"
tags: ["prompt-evaluation", "regression-testing", "llm-as-judge"]
titleEn: "A better prompt score can hide a worse answer"
titleZh: "提示词总分提高，也可能把关键问题答坏"
blocks: [{"kind": "notice", "text": {"en": "The numbers are illustrative, not measured business results. Five questions per group are useful for finding failures, but too few to establish a reliable performance change.", "zh": "数字仅用于说明，并非真实业务效果。每组五题有助于发现失败案例，但不足以可靠判断性能变化。"}, "title": {"en": "How to read the example", "zh": "如何看待这个例子"}}]
type: "workflows"
version: "Documentation example published 2026-12-28"
verified: "2026-12-29"
status: "current"
tested: false
editorial: {"score": 72, "tier": "standard", "audience": "core"}
published: "2026-12-29T08:07:30+08:00"
sources: [{"title": "프롬프트를 바꾸고 정말 나아졌는지 확인하는 방법, osFoundry에서 Claude에게 채점을 맡겼을 때", "url": "https://dev.to/bbt-ko/peurompeuteureul-baggugo-jeongmal-naajyeossneunji-hwaginhaneun-bangbeob-osfoundryeseo-claudeege-caejeomeul-matgyeosseul-ddae-p35"}]
---
<p lang="zh-CN">提示词改写后，总分上升也可能掩盖关键场景的退步。BBT 在一篇文章中用虚构文具店说明：20 道题的正确数从 14 增至 17，但退换货组从 5/5 降至 4/5。新增的“灵活应对”要求让新版在示例中答应了店里不存在的换货政策。</p>

<p lang="en">A higher overall score after a prompt rewrite can hide a regression in a critical scenario. In an illustrative stationery-store example, BBT shows correct answers rising from 14 to 17 out of 20, while the returns-and-exchanges group falls from 5/5 to 4/5. In the example, a new instruction to respond flexibly leads the revised prompt to promise an exchange the store does not offer.</p>

<p lang="zh-CN">比较自己的提示词时，可以先把问题按业务风险分组，并为每题准备参考答案。用相同题集分别运行新旧版本，记录每组结果；如果关键组退步，先逐题阅读回答，确认是否出现了不能接受的错误，再决定是否发布。五题中的一次变化也可能受偶然因素影响，因此应继续补充相关案例，而不是把比例当作稳定结论。</p>

<p lang="en">To compare your own prompts, group questions by business risk and prepare a reference answer for each one. Run the same set against both versions and record results by group. If a critical group declines, read the answers individually for unacceptable errors before deciding whether to release. A one-question change in a five-question group can also occur by chance, so add relevant cases rather than treating the percentage as a stable estimate.</p>

<p lang="zh-CN">评分方式取决于答案形式：答案必须完全一致时，可用精确匹配；不同措辞也可能表达同一意思时，可考虑用模型判断语义，并人工抽查它的判断。BBT 描述的流程是在 osFoundry 中按题组运行本地模型，再用 Claude 对照参考答案评分；这是作者介绍的操作方式，本文未对其运行结果做独立测试。</p>

<p lang="en">Choose scoring to fit the answer: exact matching works when the answer must be identical; when different wording can express the same meaning, consider a model-based semantic judge and manually check a sample of its decisions. BBT describes running a local model by question group in osFoundry and then using Claude to score responses against reference answers. That is the author’s documented workflow; we have not independently tested its results.</p>
