---
category: "open-source"
summaryEn: "EGOLESS//CHAMBER uses a disappearing order total to show what a team can record after an agent’s fix, from regression checks and independent review to the result of a walkthrough in a named environment."
summaryZh: "EGOLESS//CHAMBER 用订单总额消失的例子说明，Agent 修完后，团队怎样把回归检查、独立复核和实际走查结果留在同一张任务单上。"
tags: ["coding-agents", "verification", "code-review"]
titleEn: "The agent fixed the bug. Record what happened when you refreshed the page."
titleZh: "Agent 修完故障，把刷新页面的结果留在任务单上"
blocks: [{"kind": "notice", "text": {"en": "This article is based on the project documentation. Codex Venture did not run the workflow.", "zh": "本文依据项目文档撰写，Codex Venture 未运行这套工作流。"}, "title": {"en": "Basis", "zh": "资料范围"}}]
editorial: {"score": 71, "tier": "standard", "audience": "core"}
published: "2026-11-29T13:35:19+08:00"
sources: [{"title": "PS-Honda/egoless-chamber", "url": "https://github.com/PS-Honda/egoless-chamber"}]
---
<p lang="zh-CN">修完刷新后订单总额消失的故障，任务单上可以留下一条证据：在哪个环境打开订单，刷新后总额是否仍然显示。这是 PS-Honda 在开源项目 EGOLESS//CHAMBER 的 README 里用来说明编码 Agent 工作流的例子。项目采用 MIT 许可证，把工作笔记和验证证据保存在产品仓库之外，并给独立复核者一份新的上下文。<a href="https://github.com/PS-Honda/egoless-chamber">项目仓库</a></p>

<p lang="en">After fixing a bug that makes an order total disappear on refresh, the work item can record where the order was opened and whether the total stayed visible after reloading. PS-Honda uses this example in the EGOLESS//CHAMBER README to illustrate its workflow for coding agents. The MIT-licensed project keeps working notes and verification evidence outside the product repository and gives independent reviewers a fresh context. <a href="https://github.com/PS-Honda/egoless-chamber">Project repository</a></p>

<p lang="zh-CN">团队可以在同一张任务单上记四项内容。先写明用户刷新后应看到什么，修完后补上回归检查结果、独立复核结果，以及在哪个可访问的环境走了哪些步骤、看到了什么。如果只走查了测试环境的订单详情页，这条记录的覆盖范围就写到该环境下的打开订单和刷新页面为止。</p>

<p lang="en">A team can keep four entries on the same work item. Write down what the user should see after reloading. After the fix, add the regression check result, the independent review outcome, and the environment, steps, and observations from walking through the flow. If the walkthrough covered only the order details page in a test environment, record that it covered opening the order and refreshing the page in that environment.</p>
