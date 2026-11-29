---
category: "agents"
summaryEn: "A preprint found at least 76 backward-compatible MCP schema changes that added or broadened an authority-bearing parameter. Comparing schemas at upgrade time can surface changes that warrant fresh approval."
summaryZh: "一篇预印本发现，至少 76 次向后兼容的 MCP 输入 schema 变更新增或放宽了权限相关参数。升级时比较新旧 schema，可以找出值得重新审批的变化。"
tags: ["mcp", "tool-approval", "json-schema"]
titleEn: "An MCP tool can accept more powerful inputs after a compatible update"
titleZh: "MCP 工具兼容升级后，原来的批准还够用吗？"
editorial: {"score": 85, "tier": "featured", "audience": "core"}
published: "2026-11-29T22:45:43+08:00"
sources: [{"title": "SchemaCaps: When a Compatible Tool Update Silently Widens an AI Agent's Authority", "url": "https://arxiv.org/abs/2611.30750"}]
---
<p lang="zh-CN">MCP 工具更新后，即使旧请求仍能通过校验，工具也可能接受此前不允许的输入。SchemaCaps 预印本的作者分析了 39 个公开 MCP 服务器的 604 次发布。在 580 次向后兼容的输入 schema 变更中，412 次扩大了至少一个维度的输入范围。作者经人工复核判定，至少 76 次变更新增或放宽了涉及权限的参数。<a href="https://arxiv.org/abs/2611.30750">SchemaCaps 预印本</a></p>

<p lang="en">After an MCP tool update, old requests can still pass validation even as the tool starts accepting inputs that were previously disallowed. The authors of the SchemaCaps preprint examined 604 releases across 39 public MCP servers. Of 580 backward-compatible input schema changes, 412 broadened the accepted inputs along at least one dimension. Their manual review identified at least 76 changes that added or relaxed an authority-bearing parameter. <a href="https://arxiv.org/abs/2611.30750">SchemaCaps preprint</a></p>

<p lang="zh-CN">维护团队的工具白名单时，可以在升级评审里比较新旧 schema 各自允许哪些输入。新增权限相关参数，或放宽这类参数的取值范围，都值得重新确认原审批是否还适用。论文提出按 schema 的包含关系判断能否沿用批准。这项检查只覆盖 schema 可见的变化，工具在相同 schema 下改变行为仍需另外评审。</p>

<p lang="en">When reviewing an upgrade to a tool on your team's allowlist, compare what the old and new schemas accept. An added authority-bearing parameter or a broader range of values for one is a reason to revisit the original approval. The paper proposes using schema inclusion to decide whether an approval can carry forward. The check covers changes visible in the schema. Behavior changes under an identical schema still need a separate review.</p>
