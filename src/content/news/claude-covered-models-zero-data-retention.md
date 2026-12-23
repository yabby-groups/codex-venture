---
category: "coding"
summaryEn: "Anthropic’s covered-model policy affects some organizations using zero data retention, with eligibility and use-case exceptions worth checking before a model switch."
summaryZh: "Anthropic 对受覆盖模型的保留政策涉及部分零数据保留组织；切换模型前，还需核对企业资格和使用场景例外。"
tags: ["claude", "data-retention", "enterprise"]
titleEn: "What Claude ZDR Users Need to Check Before Switching Models"
titleZh: "使用 Claude 零数据保留的组织，切换模型前要核对什么"
type: "insights"
version: "受覆盖模型政策，2026-06-09 生效"
verified: "2026-12-24"
status: "current"
tested: false
editorial: {"score": 62, "tier": "standard", "audience": "vertical"}
published: "2026-12-24T00:03:48+08:00"
sources: [{"title": "Anthropic makes data retention mandatory on all Claude plans", "url": "https://support.claude.com/en/articles/15425996-data-retention-practices-for-covered-models"}]
---
<p lang="zh-CN">使用零数据保留（ZDR）的组织在选择 Claude 模型时，需要先确认模型和使用场景：Anthropic 称，受覆盖模型的提示词和输出通常会保留 30 天，用于安全工作；这些模型包括 Claude Opus 5.6。ZDR 指组织原本配置了不保留这类数据的安排，因此模型切换可能改变需要核对的条款。</p>

<p lang="en">Organizations using zero data retention (ZDR) need to check both the Claude model and its use case. Anthropic says prompts and outputs for covered models, including Claude Opus 5.6, are generally retained for 30 days for safety work. ZDR is an arrangement under which an organization has configured that data not to be retained, so a model change can affect the terms it needs to check.</p>

<p lang="zh-CN">根据 Anthropic 的说明，这项政策涉及在 Claude Console 中配置了旧版 ZDR 工作区、在 Claude Enterprise 中通过 ZDR 使用 Claude Code，或通过 AWS Bedrock、Google Cloud Agent Platform、Microsoft Foundry 使用 ZDR 的组织。Claude Free、Pro、Max 和 Ultra 的消费者用户不受此次更新影响：Anthropic 称这些产品原本就保留输入和输出。其他未被列为受覆盖模型的模型仍适用现有条款。</p>

<p lang="en">Anthropic says the policy concerns organizations with legacy ZDR workspaces in Claude Console, those using Claude Code with ZDR in Claude Enterprise, and those accessing Claude with ZDR through AWS Bedrock, Google Cloud Agent Platform or Microsoft Foundry. Consumer users on Claude Free, Pro, Max and Ultra are unaffected by this update: Anthropic says those surfaces already retain inputs and outputs. Existing terms remain in place for models that are not designated as covered.</p>

<p lang="zh-CN">还有两项需要单独核对的安排：符合条件的企业可以为内部使用，以及终端用户无法向 Claude 输入提示词的产品，继续通过旧版 ZDR 使用 Claude Opus 5.6 而不启用保留；部分组织还会收到通知，可使用与 ZDR 兼容的 Enterprise Frontier Safeguards。Anthropic 称该方案已向符合条件的客户开放公测。政策自 2026 年 6 月 9 日生效，具体能否使用例外或该公测仍取决于组织资格和配置。</p>

<p lang="en">Two separate arrangements also merit checking. Eligible enterprises can continue using Claude Opus 5.6 with legacy ZDR and no retention for internal use and for products whose users cannot prompt Claude. Some organizations will also be notified that they can use Enterprise Frontier Safeguards, which Anthropic describes as compatible with ZDR and now in public beta for eligible customers. The policy took effect on June 9, 2026; access to an exception or the beta depends on the organization’s eligibility and configuration.</p>
