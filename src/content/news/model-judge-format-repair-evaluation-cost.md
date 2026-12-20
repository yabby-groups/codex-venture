---
category: "coding"
summaryEn: "MultiO reports that 17 of 24 judge runs triggered a metered extraction follow-up. A reusable record separates first-pass formatting, repairs and their costs."
summaryZh: "MultiO 报告，24 次裁判运行中有 17 次触发计费的补充提取。用可复用的记录模板分别统计首次格式结果、补救和费用。"
tags: ["model-evaluation", "llm-judge", "structured-output"]
titleEn: "Count Format Repairs in the Cost of an AI Judge"
titleZh: "用 AI 裁判评估回答，别漏算格式修复成本"
blocks: [{"kind": "notice", "text": {"en": "The source does not disclose the cost of the extraction follow-ups or whether they all succeeded.", "zh": "原始资料没有给出补充提取的费用，也没有说明这些补救是否全部成功。"}, "title": {"en": "Evidence boundary", "zh": "证据边界"}}, {"code": "Study: MultiO 24-question divergence study\nEvaluation unit: one question and its judge run\nQuestions: 24\nAnswers submitted per question: 5\nAnswers read by judge per question: 4, selected on a rotating basis\nJudge: Claude Sonnet 5.5; also a panel member\n\nPer-run fields:\n- Question or run ID: [record for each run]\n- Answers presented to judge: [record for each run]\n- First output met required format: yes / no\n- Extraction follow-up triggered: yes / no\n- Follow-up cost: [record amount and currency; unknown if unavailable]\n- Follow-up produced required format: yes / no / unknown\n\nStudy summary:\n- Runs: 24\n- First outputs meeting required format: 7\n- First outputs missing required format: 17\n- Metered extraction follow-ups triggered: 17\n- Total follow-up cost: unknown; not disclosed\n- Successful follow-ups: unknown; not disclosed", "file": "", "kind": "code", "language": "text", "title": {"en": "Evaluation record template, filled with the reported study details", "zh": "评估记录模板：填入该研究已披露的信息"}}]
type: "workflows"
version: "MultiO 24-question study, December 2026"
verified: "2026-12-20"
status: "current"
tested: false
editorial: {"score": 70, "tier": "standard", "audience": "core"}
published: "2026-12-20T08:07:40+08:00"
sources: [{"title": "Our AI judge needed a second try on 17 of 24 questions", "url": "https://dev.to/getmultio/our-ai-judge-needed-a-second-try-on-17-of-24-questions-5ge5"}]
---
<p lang="zh-CN">用模型裁判比较回答时，格式修复也可能产生评估成本。MultiO 报告，在一项包含 24 个问题的研究中，裁判首次输出有 17 次未符合所需的结构化格式，随后触发了计费的补充提取。这个数字描述的是该研究中的格式问题，不能当作模型裁判的一般失败率。</p>

<p lang="en">Format repair can add to the cost of using a model to judge answers. MultiO reports that in a study of 24 questions, the judge’s first output missed the required structured format 17 times, triggering a metered extraction follow-up. That figure describes a formatting problem in this study; it is not a general failure rate for model judges.</p>

<p lang="zh-CN">MultiO 称，研究把相同的 24 个问题发给五个模型，再让裁判综合回答并列出分歧。每个问题的裁判只读取轮换选出的五份回答中的四份，裁判本身也是参评模型之一。下方模板按单次运行记录首次格式结果、补救和费用，再汇总整个研究；案例中未披露的费用和补救结果保留为未知。记录裁判看到的回答及其身份，有助于解读结果，但这些记录本身不能证明判断准确。</p>

<p lang="en">MultiO says it sent the same 24 questions to five models, then asked a judge to synthesize the answers and list divergences. For each question, the judge read a rotating four of the five answers and was itself one of the models being evaluated. The template below records first-pass formatting, follow-ups and costs per run, then summarizes the study; undisclosed costs and follow-up outcomes remain unknown. Recording what the judge saw and its role helps readers interpret the results, but does not by itself establish that its judgments were accurate.</p>
