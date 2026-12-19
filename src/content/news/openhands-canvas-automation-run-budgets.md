---
category: "agents"
summaryEn: "Eligible Canvas automations can set a dollar budget per run, though the final call may take actual spending above it."
summaryZh: "符合条件的 Canvas 自动化可以设置单次美元预算，但最后一次调用可能让实际支出超过设定值。"
tags: ["openhands", "automation", "budgets"]
titleEn: "OpenHands Canvas adds per-run budgets, with room for a final overage"
titleZh: "OpenHands 自动化可设单次预算，最后一次调用可能超额"
editorial: {"score": 75, "tier": "standard", "audience": "core"}
published: "2026-12-19T12:00:15+08:00"
sources: [{"title": "v1.56.0", "url": "https://github.com/OpenHands/OpenHands/releases/tag/v1.56.0"}]
---
<p lang="zh-CN">OpenHands Canvas 现在可以为符合条件的提示词自动化设置单次美元预算。达到预算后运行会停止，但最后一次调用仍可能让实际支出超过设定值：项目给出的测试示例中，预算为 0.025 美元，每次调用花费 0.01 美元，第三次调用后停止，运行历史记录的支出是 0.0300 美元。</p>

<p lang="en">OpenHands Canvas can now set a per-run dollar budget for eligible prompt automations. A run stops after reaching its budget, but the final call can take spending over the limit. In the project’s test example, a $0.025 budget and $0.01 calls result in a stop after the third call, with $0.0300 recorded in run history.</p>

<p lang="zh-CN">该选项出现在创建和编辑界面，仅适用于会启动新会话的内置提示词自动化，且 Automation Service 必须声明支持 <code>maxBudgetPerRun</code>。保存后可在 Settings 查看预算；编辑时清空字段并保存即可移除。运行历史会显示实际支出和达到预算的状态，因此规划费用时应为最后一次调用留出余量。</p>

<p lang="en">The option appears when creating or editing a built-in prompt automation that starts a fresh conversation, provided the Automation Service advertises support for <code>maxBudgetPerRun</code>. The saved budget appears in Settings; clear the field and save to remove it. Run history shows actual spending and the budget-reached status, so leave room for the final call when planning costs.</p>
