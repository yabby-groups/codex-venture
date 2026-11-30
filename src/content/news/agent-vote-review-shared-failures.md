---
category: "agents"
summaryEn: "In a nine-voter model, checking close votes fell behind random checks once a shared failure made individual errors common enough. Teams designing review rules have a reason to track which sources their agents share."
summaryZh: "一项九人投票模型显示，共享故障使单个投票者的错误率升高后，只查票差小的结果可能比随机抽查漏掉更多错判。设计复核规则时，可以把证据来源和票差一起记录。"
tags: ["agent"]
titleEn: "Checking only close agent votes can miss shared errors"
titleZh: "多个 Agent 共用一份材料，只查票差小的结果可能漏错"
editorial: {"score": 84, "tier": "standard", "audience": "core"}
published: "2026-11-30T13:35:38+08:00"
sources: [{"title": "Selective Verification in Multi-Agent Orchestration with Large Language Models", "url": "https://arxiv.org/abs/2611.28173"}]
---
<p lang="zh-CN">多个 Agent 如果都依据同一份错误材料，票数一边倒也可能得出错判。Ramesh Krishnamaneni 和 Muralidhar Kurni 在 11 月 20 日提交的预印本里，用九个投票者各投二元票的数学模型算了一笔账。当共享故障下单个投票者的错误率为 80% 时，优先复核票差小的结果，总体错判率为 7.93%，低于同等预期复核次数下随机抽查的 9.06%。把共享故障下的个体错误率调到 90%，在该设定下同等预期复核次数的比较中，两者变为 9.98% 和 9.41%，随机抽查反而错得更少。<a href="https://arxiv.org/abs/2611.28173">研究预印本</a></p>

<p lang="en">When several agents rely on the same flawed material, even a lopsided vote can be wrong. In a preprint submitted on November 20, Ramesh Krishnamaneni and Muralidhar Kurni analyzed a mathematical model with nine voters making binary choices. With each voter wrong 80% of the time during shared failures, reviewing close votes produced a 7.93% overall verdict error rate, compared with 9.06% for random checks at the same expected review rate. When the individual error rate during shared failures rose to 90%, the ranking flipped. At matched review rates for that setting, close-vote review yielded 9.98% error and random review yielded 9.41%. <a href="https://arxiv.org/abs/2611.28173">Research preprint</a></p>

<p lang="zh-CN">这些数字来自模型设定，实际工作流的错误率要另行测量。如果用多个 Agent 做分类或抽取，可以在票差旁记录每票依据的来源。遇到影响较大的结论，即使票数一边倒，也可以用另一份原始资料复核，尤其是各票都来自同一份材料时。</p>

<p lang="en">These figures come from the model assumptions. A production workflow needs its own error measurements. If agents vote on classification or extraction tasks, log the source behind each vote alongside the margin. For a consequential decision, a separate primary source can provide an independent check even when the vote is lopsided, especially if all the votes relied on the same material.</p>
