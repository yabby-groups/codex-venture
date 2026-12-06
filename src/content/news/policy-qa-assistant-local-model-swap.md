---
category: "coding"
summaryEn: "A CPU-only policy Q&A demo shows what to track question by question when upgrading a local generator: supported answers, refusals and response time."
summaryZh: "一组纯 CPU 的政策问答演示给出了换模时可逐题核对的三项指标：有依据的正确答案、材料不足时的拒答和响应时间。"
tags: ["rag", "local-inference", "evaluation"]
titleEn: "A local policy assistant fixed some answers with a larger model, but refused less reliably"
titleZh: "本地政策助手换上更大的模型后，几道题答对了，拒答却更不稳定"
editorial: {"score": 74, "tier": "standard", "audience": "core"}
published: "2026-12-07T02:00:34+08:00"
sources: [{"title": "brodapeethar/policy-qa-assistant", "url": "https://github.com/brodapeethar/policy-qa-assistant"}]
---
<p lang="zh-CN">在 brodapeethar 的本地政策问答演示中，把生成模型从 Qwen2.5-0.5B 换成 1.5B 后，第 2 题和第 10 题得到修正，第 11 题里的事实也答对了。项目作者同时记录了两项退步：响应更慢，材料不足时拒答也更不稳定。演示只用十份虚构的公司政策，README 标注的测试环境是 Ubuntu 24.04（WSL2），仅用 CPU。<a href="https://github.com/brodapeethar/policy-qa-assistant">项目仓库</a></p>

<p lang="en">In brodapeethar’s local policy Q&A demo, swapping the Qwen2.5-0.5B generator for a 1.5B model fixed questions 2 and 10 and got the facts right on question 11. The author also reported slower responses and less consistent refusals when the documents lacked an answer. The demo uses ten fictional company policies, and the README lists a CPU-only Ubuntu 24.04 setup under WSL2. <a href="https://github.com/brodapeethar/policy-qa-assistant">Project repository</a></p>

<p lang="zh-CN">作者用 <code>results.csv</code> 逐题记录评估结果。评审自己的文档问答系统时，可以固定文档、题目和检索设置，逐题记下答案是否正确且有出处、缺少依据时是否拒答，以及等了多久。这样就能看出，换模型修好的几道题是否值得额外等待，以及哪些原本会拒答的题需要再查。上述结果来自作者的演示。</p>

<p lang="en">The author records evaluation results one question at a time in <code>results.csv</code>. For your own model swap, keep the documents, questions and retrieval settings fixed. Record whether each answer is correct and supported, whether the assistant declines when evidence is missing, and how long it takes to respond. That gives you a way to judge whether the fixes are worth the extra wait and spot questions the new model should still decline. The results above come from the author’s demo.</p>
