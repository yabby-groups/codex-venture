---
category: "coding"
summaryEn: "Copilot’s decision models are in public preview. Use the CLI for a single routing question, or the SDK to ask several questions about the same issue. Give ambiguous reports a path to human review."
summaryZh: "Copilot 决策模型进入公开预览。CLI 可以问一道工单分流题，SDK 可以围绕同一条工单连问几题。信息不足的工单可以直接交给人工复核。"
tags: ["github-copilot", "copilot-cli", "copilot-sdk", "issue-triage"]
titleEn: "Copilot can route a GitHub issue with one multiple-choice question"
titleZh: "用一道选择题给 GitHub issue 分流"
editorial: {"score": 71, "tier": "standard", "audience": "core"}
published: "2026-12-13T08:11:55+08:00"
sources: [{"title": "Decision models in GitHub Copilot", "url": "https://blog.github.com/changelog/2026-12-12-decision-models-in-github-copilot-cli-and-sdk"}]
---
<p lang="zh-CN">要决定一条新 issue 该交给谁，现在可以让 Copilot 回答一道选择题。GitHub 在 2026 年 12 月 12 日宣布，决策模型进入公开预览，所有 Copilot 套餐都可通过 CLI 或 SDK 调用。入口面向脚本和自动化，交互式模型选择器暂未提供。</p>

<p lang="en">A script can now ask Copilot a multiple-choice question to decide where a new GitHub issue should go. GitHub announced the public preview on December 12, 2026. Decision models are available through the CLI and SDK on every Copilot plan. The preview is for programmatic use, with no entry in the interactive model picker.</p>

<p lang="zh-CN">如果脚本每次只处理一条工单，可以把标题和正文通过标准输入传给 <code>copilot -p</code>，用 <code>--decision</code> 提问，并让下游脚本读取 JSONL 输出。分流题可以设三个选项：「需要维护者介入」送给维护者，「普通处理」进入常规队列，「转人工」交给值班人员判断。比如一条只写了「升级后不能用了」的工单，缺少判断影响范围所需的信息，就可以走人工分支。</p>

<p lang="en">For a script that handles one issue at a time, pipe its title and body into <code>copilot -p</code>, ask the question with <code>--decision</code>, and have the next step read JSONL output. Give the question three routes: send “Needs a maintainer” to the maintainers, put “Routine” in the regular queue, and hand “Needs human review” to whoever is on triage duty. A report that says only “It stopped working after the upgrade” can go to human review when there’s too little detail to judge the impact.</p>

<p lang="zh-CN">如果还想判断同一条工单是否缺少复现步骤，可以用 SDK 的 <code>decisions.ask</code>，让分流题和复现题共用工单内容。一次请求最多可提交 32 道结构化问题，模型会为每个答案返回概率。若工单可能需要升级，但前两项的概率很接近，脚本可以先转人工。概率差多小才触发复核，要用自己仓库里已有人工分流结果的工单来评估。<a href="https://blog.github.com/changelog/2026-12-12-decision-models-in-github-copilot-cli-and-sdk">GitHub 发布公告</a></p>

<p lang="en">If you also need to know whether the issue has reproduction steps, use the SDK’s <code>decisions.ask</code> to ask both questions against the same issue text. A request can carry up to 32 structured questions, and decision models return probabilities for each answer. If an issue might warrant escalation and the top two choices have similar probabilities, the script can send it to human review. Use issues your team has already triaged to decide how close those probabilities need to be to trigger review. <a href="https://blog.github.com/changelog/2026-12-12-decision-models-in-github-copilot-cli-and-sdk">GitHub changelog</a></p>
