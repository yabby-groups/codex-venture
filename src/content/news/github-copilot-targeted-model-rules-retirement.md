---
category: "coding"
summaryEn: "GitHub will retire targeted model rules on January 12, 2027. Some enterprise settings will switch from Disabled to “Let organizations decide,” and admins should review any rules that make models optional."
summaryZh: "GitHub 将于 2027 年 1 月 12 日移除组织定向规则。部分企业层的模型设置将从「禁用」改为「由组织决定」，管理员也应单独核对把模型设为「可选」的旧规则。"
tags: ["github-copilot", "model-policy", "enterprise-administration"]
titleEn: "Copilot is retiring targeted model rules. Which settings should admins check before January 12?"
titleZh: "Copilot 将移除组织定向模型规则，1 月 12 日前该查哪些设置？"
editorial: {"score": 71, "tier": "standard", "audience": "vertical"}
published: "2026-12-02T14:00:10+08:00"
sources: [{"title": "Targeted organization model rules are closing down", "url": "https://blog.github.com/changelog/2026-12-01-deprecation-of-org-model-targeting-rules-preview"}]
---
<p lang="zh-CN">GitHub 将在 2027 年 1 月 12 日移除 Copilot Business 和 Enterprise 的组织定向模型规则预览，涉及 github.com 和 GHE.com。迁移当天，如果某条规则为指定组织启用了一个在企业层设为禁用的模型，GitHub 会把企业层改为「由组织决定」（Let organizations decide），在规则指定的组织中启用该模型，并在其余组织中将它设为禁用。GitHub 已于 12 月 1 日停止向此前未使用这项功能的企业开放预览。</p>

<p lang="en">GitHub will remove the targeted organization model rules preview for Copilot Business and Enterprise on github.com and GHE.com on January 12, 2027. If a rule enables a model for selected organizations while the enterprise setting disables it, GitHub will switch the enterprise setting to “Let organizations decide,” enable the model in the named organizations, and explicitly disable it in all others. Enterprises that hadn’t used targeted rules lost the option to start on December 1.</p>

<p lang="zh-CN">迁移前，先对照旧规则和企业层的模型设置，再检查各组织的对应配置。GitHub 会把启用规则写入指定组织的模型设置，随后删除所有旧规则。公告也明确将「可选」规则列入删除范围，因此这类规则值得单独核对。如果要提前迁移，可以先在各组织的模型设置中配置相应模型，或调整企业层设置，然后删除旧规则。</p>

<p lang="en">Before the migration, compare your targeted rules with the enterprise model settings, then check the corresponding settings in each organization. GitHub will apply enable rules to the named organizations’ model settings and then delete all targeted rules. The deletion also covers rules that make a model optional, so review those separately. To migrate early, set the models at the organization level or adjust the enterprise settings, then delete the old rules.</p>

<p lang="zh-CN">如果企业已用 enterprise teams 模式预览管理模型策略，旧定向规则目前不生效，无需为这次迁移操作。若要手动迁移这些旧规则，须在 1 月 12 日前关闭该模式。若在规则移除后才关闭，GitHub 表示会尽力恢复用户的模型访问权限。<a href="https://blog.github.com/changelog/2026-12-01-deprecation-of-org-model-targeting-rules-preview">GitHub 变更公告</a></p>

<p lang="en">If your enterprise uses the enterprise teams mode preview for model policy, targeted rules are already inactive and no action is required. To migrate those old rules manually, turn off that mode before January 12. If you turn it off after the rules are removed, GitHub says it will restore model access on a best-effort basis. <a href="https://blog.github.com/changelog/2026-12-01-deprecation-of-org-model-targeting-rules-preview">GitHub changelog</a></p>
