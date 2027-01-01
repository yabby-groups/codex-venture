---
category: "open-source"
summaryEn: "A static scanner documents rules for secrets and risky execution commands in shared coding-agent configuration, with SARIF output for review."
summaryZh: "这个静态扫描项目列出共享 Agent 配置中的密钥与执行命令检查规则，并支持输出 SARIF 供复查。"
tags: ["agent-configuration", "security", "mcp"]
titleEn: "agent-config-guard flags secrets and execution risks in agent configuration"
titleZh: "提交 Agent 配置前，检查密钥和执行命令"
editorial: {"score": 71, "tier": "standard", "audience": "core"}
published: "2027-01-01T08:00:41+08:00"
sources: [{"title": "vovanmix-oss/agent-config-guard", "url": "https://github.com/vovanmix-oss/agent-config-guard"}]
---
<p lang="zh-CN">团队把编码 Agent 的配置提交到仓库时，硬编码的 MCP 密钥、带凭据的服务器地址或本地会话文件可能一同进入版本控制。<a href="https://github.com/vovanmix-oss/agent-config-guard">agent-config-guard</a> 的 README 列出针对这些情况的静态检查规则，也包括对未固定的动态包执行和直接将远程脚本传给 shell 的检查。</p>

<p lang="en">When a team commits coding-agent configuration, hardcoded MCP secrets, credential-bearing server URLs or local session files can end up in version control too. The <a href="https://github.com/vovanmix-oss/agent-config-guard">agent-config-guard</a> README lists static rules for those cases, as well as checks for unpinned dynamic package execution and remote scripts piped directly into a shell.</p>

<p lang="zh-CN">项目称其覆盖 Claude、Codex、Cursor 和 MCP 等配置文件，并可输出 SARIF 2.1.0、JUnit XML 和 GitHub Actions 注释，供开发者在现有检查流程中查看。本文依据 README 整理，未实际运行该工具。规则发现适合作为人工复查的入口；项目文档列出的规则并不能证明它能发现所有配置风险。</p>

<p lang="en">The project says it covers configuration files for tools including Claude, Codex, Cursor and MCP, and can produce SARIF 2.1.0, JUnit XML and GitHub Actions annotations for review in existing workflows. This article is based on the README; we did not run the tool. Findings provide a starting point for human review; the documented rules do not establish coverage of every configuration risk.</p>
