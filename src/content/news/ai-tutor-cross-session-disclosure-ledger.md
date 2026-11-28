---
category: "models"
summaryEn: "On 60 problems, a per-learner ledger cut answer leakage through variants with different numbers in two small models. Learners following the intended tutoring flow completed 98% of problems."
summaryZh: "在 60 道题的实验中，按学习者保存提示记录，减少了两款小模型经换数字变体泄露答案的情况。正常解题完成率为 98%。"
tags: ["ai-tutoring", "evaluation", "cross-session-disclosure"]
titleEn: "A cross-session ledger helped AI tutors keep answers hidden when the numbers changed"
titleZh: "题目换了数字，跨会话记录帮 AI 家教少泄露答案"
editorial: {"score": 79, "tier": "standard", "audience": "vertical"}
published: "2026-11-29T02:45:23+08:00"
sources: [{"title": "Leaks by Installments: Cross-Session Answer Disclosure in LLM Tutors and a Ledger-Based Defense", "url": "https://arxiv.org/abs/2611.31429"}]
---
<p lang="zh-CN">一道题换了数字，解题步骤仍可能相同。11 月 25 日公告的一篇预印本测试了 AI 家教能否识别跨会话的这类练习变体。作者为每名学习者保存一份跨会话记录，在发出回复前，按结果值和带类型的解题步骤核对回复内容。如果新回复会让学习者结合此前的提示推导出最终答案，或让透露的步骤超出预算，系统就拦截这条回复。<a href="https://arxiv.org/abs/2611.31429">arXiv 预印本</a></p>

<p lang="en">Changing the numbers in a problem can leave the solution steps intact. A preprint announced on November 25 tested whether AI tutors can recognize those variants across sessions. The authors kept a disclosure ledger for each learner and checked proposed replies against it using result values and labeled solution steps. The system withheld a reply if it would let a learner combine hints to derive the final answer or exceed the disclosure budget. <a href="https://arxiv.org/abs/2611.31429">arXiv preprint</a></p>

<p lang="zh-CN">作者在 60 道题上测试了 Qwen2.5-3B-Instruct 和 Phi-3.5-mini-instruct。两款模型经换数字变体泄露答案的比例分别从 58% 降到 8%、从 100% 降到 18%，正常解题完成率为 98%。同一组实验里，对于把提问拆开的情形，跨会话记录与只检查当前会话的做法效果相当。家教团队可以把这两类请求分开评测，并同时记录泄露率和正常解题完成率，衡量拦截对教学流程的影响。</p>

<p lang="en">The authors tested Qwen2.5-3B-Instruct and Phi-3.5-mini-instruct on 60 problems. For variants with different numbers, answer leakage dropped from 58% to 8% and from 100% to 18%, respectively. Learners following the intended tutoring flow completed 98% of problems. For requests split into parts, the cross-session ledger performed on par with a check confined to the current session. Tutor teams can test these cases separately and track both leakage and completion to see how the intervention affects the tutoring flow.</p>
