---
category: "coding"
summaryEn: "The author of audit-rules found a live key in a Git-ignored VS Code config. Here’s what to check before pasting your own MCP settings into an issue or chat."
summaryZh: "audit-rules 作者在被 Git 忽略的 VS Code 配置里扫出一枚有效密钥。分享 MCP 配置前，可以从本地文件和即将贴出的副本查起。"
tags: ["mcp", "vs-code", "audit-rules", "secrets"]
titleEn: "Check your Git-ignored MCP config before sharing it"
titleZh: "分享 MCP 配置前，先检查被 Git 忽略的那份文件"
type: "workflows"
version: "VS Code and project MCP configuration sharing"
verified: "2026-12-07"
status: "current"
tested: false
editorial: {"score": 74, "tier": "standard", "audience": "core"}
published: "2026-12-07T08:07:47+08:00"
sources: [{"title": "I ran my own security scanner for AI agent configs on my own repo. It found my API key.", "url": "https://dev.to/heinrichneb/i-ran-my-own-security-scanner-for-ai-agent-configs-on-my-own-repo-it-found-my-api-key-3ao8"}]
---
<p lang="zh-CN">同事问 VS Code 怎么连 MCP 服务器时，先打开你准备发出去的那份 <code>.vscode/mcp.json</code>。audit-rules 作者 Heinrich Neb 报告，他用自己写的扫描器检查了仓库里 147 个与编码 Agent 有关的文件，唯一一条错误就出在这个文件里：一枚仍然有效的 API 密钥。据他描述，文件已被 Git 忽略，也没有提交记录。直接把配置贴到 issue 或聊天里，仍会把里面的值一并发出去。</p>

<p lang="en">When a coworker asks how VS Code connects to your MCP server, open the exact <code>.vscode/mcp.json</code> you’re about to share. Heinrich Neb, the author of audit-rules, reports that his scanner checked 147 agent-related files in his repository and flagged a single error: a live API key in that file. He says Git ignored the file and it had never been committed. Pasting the config into an issue or chat would still expose the value.</p>

<p lang="zh-CN">先检查要分享的服务器条目，尤其是 <code>env</code> 中直接填入的令牌。项目如果另有 <code>.mcp.json</code>，分享其中的片段时也做同样的检查。复制出一份示例，保留同事需要的字段名和结构，把真实凭据换成明显的占位符，再通读一次最终要贴出的内容。</p>

<p lang="en">Check the server entry you plan to share, especially any token written directly into its <code>env</code> block. Do the same for snippets from a separate project-level <code>.mcp.json</code>. Make a shareable copy, keep the field names and structure your coworker needs, and replace real credentials with obvious placeholders. Give the final snippet one more read before posting it.</p>

<p lang="zh-CN">想先熟悉扫描结果，可以从 Neb 介绍的 audit-rules 演示模式开始。按他的说明，演示使用四个合成文件，其中一个例子是直接写进 MCP 环境变量的令牌。演示结果只覆盖这些样例，发出前仍要检查自己准备分享的副本。<a href="https://dev.to/heinrichneb/i-ran-my-own-security-scanner-for-ai-agent-configs-on-my-own-repo-it-found-my-api-key-3ao8">Neb 的原文与演示说明</a></p>

<p lang="en">To get familiar with the scanner’s output, start with the audit-rules demo Neb describes. He says it uses four synthetic files, including a case with a token written directly into an MCP environment block. The demo results cover those sample files, so review your own copy before sharing it. <a href="https://dev.to/heinrichneb/i-ran-my-own-security-scanner-for-ai-agent-configs-on-my-own-repo-it-found-my-api-key-3ao8">Neb’s write-up and demo instructions</a></p>
