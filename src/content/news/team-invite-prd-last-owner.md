---
category: "coding"
summaryEn: "Give your coding agent a copyable role table and acceptance criteria for invite expiry, duplicate invites, and workspace access after removal."
summaryZh: "一段可直接贴进 PRD 的角色表和验收条件，帮你在开工前定下邀请何时失效、重复发邀怎么处理，以及移除成员后何时收回访问权限。"
tags: ["saas", "prd", "permissions", "coding-agents"]
titleEn: "Before the last Owner leaves, who takes over billing?"
titleZh: "最后一位 Owner 退出前，谁来接管账单？"
blocks: [{"kind": "notice", "text": {"en": "The template uses two roles, sets a 48-hour expiry, and leaves the original invite intact when a duplicate is requested. Confirm those choices with whoever handles billing before you hand the spec to a coding agent.", "zh": "模板采用两个角色，邀请有效期为 48 小时，重复发邀时保留原邀请。交给编程 Agent 前，先和负责账单的人确认这三项约定。"}, "title": {"en": "Defaults to agree on", "zh": "先确认这三个默认值"}}, {"code": "## 工作区邀请与角色 / Workspace invites and roles\n\n| 角色 / Role | 可以 / Can | 禁止 / Cannot |\n| --- | --- | --- |\n| Owner | 邀请成员、管理账单、将所有权转交给现有成员 / Invite members, manage billing, transfer ownership to an existing member | 作为最后一位 Owner 时退出、被移除或被降级 / Leave, be removed, or be demoted while the sole Owner |\n| Member | 使用工作区，接受所有权转交 / Use the workspace and accept an ownership transfer | 发出邀请、管理账单或变更角色 / Send invites, manage billing, or change roles |\n\n### 验收条件 / Acceptance criteria\n\n- 邀请发出满 48 小时后，拒绝接受且不创建成员资格。 / At 48 hours after sending, reject acceptance without creating a membership.\n- 同一工作区已有发给同一邮箱的有效待接受邀请时，返回原邀请，不新建、不重发，也不延长有效期。 / If the workspace already has a valid pending invite for that email, return it without creating or resending an invite or extending its expiry.\n- 工作区只有一位 Owner 时，拒绝退出、移除和降级操作。接任成员接受转交后，确认其已能管理账单，再允许原 Owner 退出。 / With one Owner remaining, reject leaving, removal, and demotion. After the successor accepts the transfer, verify that they can manage billing before allowing the previous Owner to leave.\n- 移除成员后，即使其原有会话仍有效，下一次工作区请求也应被拒绝。 / After a member is removed, deny their next workspace request even if their existing session is still valid.", "file": "PRODUCT_REQUIREMENTS.md", "kind": "code", "language": "text", "title": {"en": "Copyable PRD section", "zh": "可粘贴到 PRD 的片段"}}]
type: "tutorials"
version: "SaaS workspace invites and ownership"
verified: "2026-12-12"
status: "current"
tested: false
editorial: {"score": 78, "tier": "standard", "audience": "core"}
published: "2026-12-12T16:05:13+08:00"
sources: [{"title": "How to write a PRD for team invites and roles: pending invites, expiry, and last-owner protection your AI agent won't guess", "url": "https://dev.to/web-dev-mehedi/how-to-write-a-prd-for-team-invites-and-roles-pending-invites-expiry-and-last-owner-protection-4kdk"}]
---
<p lang="zh-CN">最后一位 Owner 点下「退出工作区」时，先看接任者是否已经取得账单管理权限。只要交接还没完成，就拒绝退出。同一条规则也应覆盖移除和降级，否则工作区仍可能失去唯一能管理账单的人。</p>

<p lang="en">When the last Owner clicks “Leave workspace,” check whether their successor already has permission to manage billing. Block the departure until the handoff is complete. Apply the same rule to removal and demotion, which can also leave the workspace without anyone authorized to manage billing.</p>

<p lang="zh-CN">MD Mehedi Hasan 在团队邀请规格的文章里，把角色禁止的操作单独列成一栏。他还点出三个容易漏写的场景：邀请过期、同一人收到重复的待接受邀请，以及成员被移除后仍持有有效会话。下面的模板把这些场景改写成可交给编程 Agent 的验收条件，具体策略是供产品团队确认的示例。<a href="https://dev.to/web-dev-mehedi/how-to-write-a-prd-for-team-invites-and-roles-pending-invites-expiry-and-last-owner-protection-4kdk">阅读 Hasan 的原文</a></p>

<p lang="en">In his article on specifying team invites, MD Mehedi Hasan gives each role a column for actions it’s forbidden to take. He also calls out expired invites, duplicate pending invites, and sessions that remain valid after a member is removed. The template turns those cases into acceptance criteria you can hand to a coding agent, with sample policy choices for your team to confirm. <a href="https://dev.to/web-dev-mehedi/how-to-write-a-prd-for-team-invites-and-roles-pending-invites-expiry-and-last-owner-protection-4kdk">Read Hasan’s article</a></p>
