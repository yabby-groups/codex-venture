---
category: "coding"
summaryEn: "A new GitHub MCP tool lets agents discover code quality findings before inspecting one. Repository settings, permissions, and plan determine availability."
summaryZh: "GitHub MCP 新工具让 Agent 先发现代码质量问题，再查看其中一项；使用前需要核对仓库设置、权限和套餐。"
tags: ["github-mcp-server", "code-quality", "coding-agents"]
titleEn: "GitHub MCP can now list code quality findings for agents"
titleZh: "GitHub MCP 让 Agent 先列出代码质量问题，再查看详情"
editorial: {"score": 69, "tier": "standard", "audience": "core"}
published: "2026-12-18T18:00:38+08:00"
sources: [{"title": "List GitHub Code Quality findings with the GitHub MCP server", "url": "https://blog.github.com/changelog/2026-12-17-list-github-code-quality-findings-with-the-github-mcp-server"}]
---
<p lang="zh-CN">GitHub MCP server 新增 <code>list_code_quality_findings</code> 工具，让编码 Agent 可以先列出仓库中的代码质量问题，再选一项查看详情和处理，无需事先知道问题编号。它支持查询开放或已忽略的问题、按时间排序以及分页；Agent 可将选中的问题交给已有的 <code>get_code_quality_finding</code> 工具进一步查看。</p>

<p lang="en">The GitHub MCP server has added <code>list_code_quality_findings</code>, allowing a coding agent to list repository code quality findings before choosing one to inspect and address, without knowing its finding number in advance. The tool can retrieve open or dismissed findings, sort them by age, and paginate results. An agent can then pass a finding to the existing <code>get_code_quality_finding</code> tool for details.</p>

<p lang="zh-CN">GitHub 给出的提问示例包括：“列出这个仓库最近的 10 个开放代码质量问题，并修复第一个。”使用前，需要在 GitHub MCP server 配置中启用 <code>code_quality</code> 工具集，仓库也须启用 GitHub Code Quality，使用者须有查看问题的权限。该功能面向 GitHub Team 和 Enterprise Cloud，不适用于 GitHub Enterprise Server。</p>

<p lang="en">One prompt GitHub suggests is: “Show me the 10 most recent open code quality findings in this repository and fix the first one.” To use the tool, enable the <code>code_quality</code> toolset in the GitHub MCP server configuration, enable GitHub Code Quality for the repository, and ensure you have permission to view its findings. GitHub Code Quality is available on GitHub Team and Enterprise Cloud, but not GitHub Enterprise Server.</p>
