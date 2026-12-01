---
category: "coding"
summaryEn: "GitHub removed Claude Opus 4.8 (fast) from Copilot on November 30. Workflows that pin it need a supported model, and Business or Enterprise teams with custom model policies may need an admin to enable the replacement."
summaryZh: "GitHub 11 月 30 日下架 Claude Opus 4.8 (fast)。仍指定该模型的工作流需要改用受支持的模型，使用自定义模型策略的 Business 或 Enterprise 团队可能需要管理员开放替代模型。"
tags: ["github-copilot", "claude-opus"]
titleEn: "Copilot retired Claude Opus 4.8 (fast). Which teams need to change a model policy?"
titleZh: "Copilot 退役 Claude Opus 4.8 (fast)，哪些团队需要调整模型策略？"
editorial: {"score": 66, "tier": "standard", "audience": "core"}
published: "2026-12-01T12:29:13+08:00"
sources: [{"title": "Claude Opus 4.8 (fast) deprecated on November 30, 2026", "url": "https://github.blog/changelog/2026-11-30-claude-opus-4-8-fast-deprecated-on-november-30-2026"}]
---
<p lang="zh-CN">GitHub 在 2026 年 11 月 30 日从所有 Copilot 使用场景中退役了 Claude Opus 4.8 (fast)。这款模型已从模型选择器下架，退役范围涵盖 Copilot Chat、行内编辑、Ask 和 Agent 模式以及代码补全。GitHub 建议将仍指定该模型的工作流和集成改为使用受支持的模型，公告推荐的是最新的 Claude Opus 模型。<a href="https://github.blog/changelog/2026-11-30-claude-opus-4-8-fast-deprecated-on-november-30-2026">GitHub 更新日志</a></p>

<p lang="en">GitHub retired Claude Opus 4.8 (fast) across all Copilot experiences on November 30, 2026. The model is gone from the picker, and the retirement covers Copilot Chat, inline edits, Ask and Agent modes, and code completions. GitHub recommends updating workflows and integrations that still specify the retired model to use a supported one. Its suggested replacement is the latest Claude Opus model. <a href="https://github.blog/changelog/2026-11-30-claude-opus-4-8-fast-deprecated-on-november-30-2026">GitHub changelog</a></p>

<p lang="zh-CN">Copilot Business 和 Enterprise 组织如果保留了全局默认启用设置，且没有单独禁用建议的替代模型，GitHub 会自动为组织启用它。用户可以在受支持的 Copilot Chat 模型选择器中查看。如果组织关闭了全局默认设置，或单独禁用了替代模型，管理员可在 Copilot 设置中检查该模型的策略，并按需开放访问。</p>

<p lang="en">For Copilot Business and Enterprise, GitHub automatically enables the suggested replacement if the organization keeps default model enablement on and hasn’t explicitly disabled that model. Users can check the model picker in supported Copilot Chat experiences. If the organization turned off the global default or explicitly disabled the replacement, an administrator can review the replacement’s model policy in Copilot settings and enable access if needed.</p>
