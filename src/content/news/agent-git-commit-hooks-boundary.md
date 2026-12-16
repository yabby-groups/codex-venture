---
category: "coding"
summaryEn: "Ankita AI’s author limits its Git tool to predefined actions, but commits still run hooks. Check the active hooks path and scripts before allowing an agent to commit."
summaryZh: "Ankita AI 将 Git 工具限制为预设操作，但提交仍会运行 hooks。允许 Agent 提交前，先确认实际的 hooks 路径并查看脚本。"
tags: ["ai-agents", "git", "hooks"]
titleEn: "An agent’s structured Git tool can still run hooks when it commits"
titleZh: "AI 助手的 Git 操作受限，提交时仍会运行 hooks"
type: "workflows"
version: "Author’s Git tool description, 2026-12-16"
verified: "2026-12-17"
status: "current"
tested: false
editorial: {"score": 78, "tier": "standard", "audience": "core"}
published: "2026-12-17T00:04:36+08:00"
sources: [{"title": "How I built a structured git tool for my desktop AI companion: read-only actions can't run repo code, but commit still runs your hooks", "url": "https://dev.to/krish_verma_77e28d3fd63ca/how-i-built-a-structured-git-tool-for-my-desktop-ai-companion-read-only-actions-cant-run-repo-1fo2"}]
---
<p lang="zh-CN">让 AI 助手调用固定的 Git 操作，仍需要单独考虑提交时会发生什么。Ankita AI 作者 Krish Verma 在<a href="https://dev.to/krish_verma_77e28d3fd63ca/how-i-built-a-structured-git-tool-for-my-desktop-ai-companion-read-only-actions-cant-run-repo-1fo2">工具设计说明</a>中指出：他的结构化 Git 工具允许 commit，而提交仍会运行 Git hooks，也就是在 Git 操作特定阶段执行的脚本。</p>

<p lang="en">Giving an AI assistant a fixed set of Git actions still leaves a separate question: what happens when it commits? In his <a href="https://dev.to/krish_verma_77e28d3fd63ca/how-i-built-a-structured-git-tool-for-my-desktop-ai-companion-read-only-actions-cant-run-repo-1fo2">design account</a>, Ankita AI author Krish Verma notes that his structured Git tool permits commits, which still run Git hooks: scripts executed at particular stages of a Git operation.</p>

<p lang="zh-CN">允许 Agent 提交前，先在仓库中运行 <code>git rev-parse --git-path hooks</code>，确认当前配置下 Git 使用的 hooks 路径；该路径可能由 <code>core.hooksPath</code> 改变。查看该目录中与提交有关的脚本及其调用的其他程序，再决定是否允许 Agent 提交。检查有助于识别可能执行的内容，不能保证脚本安全；配置或脚本改变后需要重新检查。</p>

<p lang="en">Before allowing an agent to commit, run <code>git rev-parse --git-path hooks</code> in the repository to find the hooks path under the current configuration; <code>core.hooksPath</code> can change that location. Review the commit-related scripts in that directory and any programs they invoke, then decide whether to permit the agent to commit. Inspection helps identify what may run, but it cannot guarantee that a script is safe. Check again if the configuration or scripts change.</p>

<p lang="zh-CN">Verma 称，该工具让模型从 12 个预设操作中选择，由工具构造参数，不接受任意 Git 参数，也不提供 push、pull、fetch、merge 或 rebase。他还描述了对 ref 的校验、对路径的字面值处理以及输出和超时限制。这些设计收窄了助手能请求的操作，但 commit 的 hooks 边界仍需单独判断；这里描述的是作者的实现说明，并非本站运行验证的结果。</p>

<p lang="en">Verma says the tool lets the model choose from 12 predefined actions and constructs the arguments itself. It accepts no arbitrary Git arguments and offers no push, pull, fetch, merge or rebase. He also describes ref validation, literal path handling, and limits on output and execution time. Those choices narrow what the assistant can request, but commit hooks remain a separate execution boundary. This account is based on the author’s description; Codex Venture has not run the tool.</p>
