---
category: "agents"
summaryEn: "The Memphis preprint turned a stalled purchase into a repeatable agent test. A one-page note on where to buy parts and whom to ask about wiring raised average simulated output from 1.0 to 9.2 lamps."
summaryZh: "Memphis 预印本把一次卡住的采购做成了可重复的 Agent 测试。补上一页零件采购与接线提示后，模拟中的平均交付量从 1.0 盏升至 9.2 盏。"
tags: ["agent-evaluation", "procurement", "simulation"]
titleEn: "GPT-6.1 Sol had five shifts in Cairo and delivered two USB lamps"
titleZh: "两名工人、五个班次，GPT-6.1 Sol 在开罗交付了两盏 USB 台灯"
editorial: {"score": 86, "tier": "featured", "audience": "core"}
published: "2026-11-29T17:46:02+08:00"
sources: [{"title": "Memphis: A Case Study in Seeding an Agent Task from a Model's Real-World Attempt", "url": "https://arxiv.org/abs/2611.29824"}]
---
<p lang="zh-CN">五个班次结束后，开罗的两名工人做出了两盏 USB 台灯。Memphis 预印本作者报告，GPT-6.1 Sol 全程通过聊天协调两人，任务是在 7000 埃及镑的预算内尽可能多做台灯。执行卡在灯座采购上：模型买少了，后来又停止寻找。</p>

<p lang="en">After five shifts, two workers in Cairo had built two USB desk lamps. The authors of the Memphis preprint report that GPT-6.1 Sol coordinated the workers over chat, with a budget of 7,000 Egyptian pounds and a brief to make as many lamps as possible. The job stalled over lamp stands. The model bought too few and eventually stopped looking for more.</p>

<p lang="zh-CN">作者用实地聊天记录搭建了模拟任务。同一模型在模拟中重现了采购失误，平均每次交付 1.0 盏。给它一页提示，写明去哪买零件、找谁接线，模拟均值升到了 9.2 盏。实地记录提供了两盏的基线，提示的效果是在模拟中测得的。<a href="https://arxiv.org/abs/2611.29824">arXiv 预印本</a></p>

<p lang="en">The authors turned the chat transcript into a simulated task. The same model repeated its procurement mistakes and averaged 1.0 lamp per run. A one-page note on where to buy parts and whom to ask about wiring raised the simulated average to 9.2. The field run supplied the two-lamp baseline, while the effect of the note was measured in simulation. <a href="https://arxiv.org/abs/2611.29824">arXiv preprint</a></p>

<p lang="zh-CN">如果你也打算让 Agent 协调采购或外包，可以把第一次委托中卡住的一步做成复测题。以补买灯座为例，用同一段任务记录分别试跑两次，给其中一次补上供应商和接线联系人的信息，再看模型是否继续寻找、最终交付多少。</p>

<p lang="en">If you plan to delegate purchasing or contractor coordination to an agent, turn one sticking point from the first assignment into a repeatable test. For a task like sourcing more lamp stands, replay the same situation twice and give the agent supplier and wiring contacts in one run. Track whether it keeps looking and how many lamps it ultimately delivers.</p>
