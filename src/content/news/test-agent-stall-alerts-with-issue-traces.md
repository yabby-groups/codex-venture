---
category: "agents"
summaryEn: "AheadKit’s revised progress rule cleared six false alerts and introduced six others. Two issue-triage traces let you check for the same tradeoff in your own monitor."
summaryZh: "AheadKit 调整进展判定后，消除了六次误报，又添了六次。用两条工单轨迹检查自己的告警有没有把误报转移到另一类正确运行上。"
tags: ["agent-evaluation", "observability", "regression-testing"]
titleEn: "Two traces to test whether your agent’s stall alert fires too soon"
titleZh: "用两条工单轨迹检查 Agent 的卡住告警"
blocks: [{"items": [{"en": "List the issues and answer from the list. Keep a trace where the delivered list includes everything needed to answer, then check whether the alert flags it.", "zh": "列出工单后直接作答。保留一条列表已包含作答所需信息的轨迹，查看告警是否仍然触发。"}, {"en": "List the issues, receive the same list again, open the correct issue, and answer. Make the detail view supply a fact needed for the answer, then check which steps the rule credits.", "zh": "列出工单，再收到一次相同列表，打开正确工单后作答。让详情页提供作答所需的一条事实，再检查规则给哪些步骤记了进展。"}], "kind": "steps", "title": {"en": "Two traces to keep as regression cases", "zh": "留作回归用例的两条轨迹"}}]
type: "workflows"
version: "November triage set, December 5, 2026 author-reported rescore"
verified: "2026-12-05"
status: "current"
tested: false
editorial: {"score": 86, "tier": "featured", "audience": "core"}
published: "2026-12-05T20:02:16+08:00"
sources: [{"title": "Counting the List as Progress Fixed Six Runs and Broke Six Others", "url": "https://dev.to/aheadkit/counting-the-list-as-progress-fixed-six-runs-and-broke-six-others-5d35"}]
---
<p lang="zh-CN">工单 Agent 先拿到列表，重复列了一遍，再打开正确工单，最后答对。AheadKit 在公开复盘里记录了这条触发卡住告警的轨迹。重评分规则只要看到工具实际返回的列表里出现目标工单号，就把这条事实记为已经获得。重复列表和打开详情都没有带来规则认可的新进展，于是这条最终答对的运行也被标记。</p>

<p lang="en">The agent listed the issues, got the same list again, opened the right issue, and answered correctly. AheadKit’s public write-up describes how that trace still triggered a stall alert. Under the revised scoring rule, the target issue number counted as acquired as soon as it appeared in the delivered list. The repeated list and the detail call added no progress the rule recognized, so the alert fired on a run that ultimately got the answer right.</p>

<p lang="zh-CN">AheadKit 报告，重评分使用同一批 429 次运行。给列表记进展后，六次直接根据列表答对的运行解除了误报，同时又有六次正确运行被标记。给自己的告警改规则时，可以用下面两条轨迹做回归检查。逐步对照实际返回文本，看看列表只提供了工单编号，还是已经给出了作答所需的事实。记录新旧规则分别标记了哪条轨迹，即使误报总数一样，也能看出哪种行为受到了影响。<a href="https://dev.to/aheadkit/counting-the-list-as-progress-fixed-six-runs-and-broke-six-others-5d35">AheadKit 的重评分复盘</a></p>

<p lang="en">AheadKit reports rescoring the same 429 runs. Giving the list credit cleared six false alerts on runs that answered directly from it and newly flagged six other correct runs. Use the two traces below as regression cases when you change your own stall rule. Read the actual tool response at each step and check whether the list supplied an issue number or the fact needed to answer. Record which traces each rule flags. The false-alert total can stay flat while the affected behavior changes. <a href="https://dev.to/aheadkit/counting-the-list-as-progress-fixed-six-runs-and-broke-six-others-5d35">AheadKit’s rescoring write-up</a></p>
