---
category: "coding"
summaryEn: "SilentDiff’s examples show how a pre-merge report can draw attention to deleted files, changed instructions and unsupported test claims, while leaving the final review to a developer."
summaryZh: "SilentDiff 的示例展示了一份合并前报告如何提示删除文件、修改指令和缺少记录的测试声明，最终仍需开发者复查。"
tags: ["coding-agents", "code-review", "git"]
titleEn: "SilentDiff flags the changes a coding agent might leave behind"
titleZh: "合并代理代码前，SilentDiff 提醒你看删除和指令改动"
type: "insights"
version: "Project page and demonstration accessed 2027-01-01"
verified: "2027-01-01"
status: "current"
tested: false
editorial: {"score": 72, "tier": "standard", "audience": "core"}
published: "2027-01-01T16:06:35+08:00"
sources: [{"title": "Show HN: SilentDiff – audit what your AI coding agent changed vs. what you asked", "url": "https://cozec.github.io/silentdiff"}]
---
<p lang="zh-CN">合并编程代理的改动前，SilentDiff 的项目页面建议把 Git diff 交给它检查：示例报告会提示删除文件、移除安全指令和修改代理配置，并提醒读者检查被删除定义的调用方和测试。</p>

<p lang="en">Before merging a coding agent’s changes, SilentDiff’s project page shows how to pass a Git diff to the tool for review. Its example report flags deleted files, removed safety directives and changed agent configuration, and prompts readers to check callers and tests for removed definitions.</p>

<p lang="zh-CN">作者展示的另一个会话示例还标出了强制推送、递归删除命令，以及声称测试通过但记录中没有测试命令的情况。页面同时列出人工复查清单，包括阅读删除的文件并自行重跑测试。这些是作者提供的演示，并不能证明工具能发现所有越界改动；项目入口见 <a href="https://cozec.github.io/silentdiff">SilentDiff 页面</a>。</p>

<p lang="en">In another example, the author flags a force push, a recursive deletion command and a claim that tests passed when the transcript contains no test command. The page also provides a manual checklist: read deleted files and rerun tests yourself. These are author-provided demonstrations, not evidence that the tool catches every out-of-scope change. See the <a href="https://cozec.github.io/silentdiff">SilentDiff project page</a>.</p>
