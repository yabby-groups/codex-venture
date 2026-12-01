---
category: "coding"
summaryEn: "Claude Code v2.1.333 gives local reviews a shared rules file. If your edit seems to have no effect, check the root REVIEW.md on the default branch."
summaryZh: "Claude Code v2.1.333 为本地审查加入仓库级规则文件。刚改的要求没体现在审查里时，先看默认分支根目录下的 REVIEW.md。"
tags: ["claude-code", "code-review"]
titleEn: "Claude Code reads local review rules from the default branch"
titleZh: "Claude Code 从默认分支读取本地审查规则"
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2026-12-01T10:00:11+08:00"
sources: [{"title": "v2.1.333", "url": "https://github.com/anthropics/claude-code/releases/tag/v2.1.333"}]
---
<p lang="zh-CN">Claude Code v2.1.333 在 11 月 30 日发布。根据 <code>claude-code-publisher</code> 的发布说明，本地执行 <code>/code-review</code> 时，会遵循仓库默认分支根目录下的 <code>REVIEW.md</code>。因此，如果新规则还只在当前功能分支里，本地审查仍会按默认分支上的版本执行。<a href="https://github.com/anthropics/claude-code/releases/tag/v2.1.333">发布说明</a></p>

<p lang="en">Claude Code v2.1.333 shipped on November 30. According to the release notes posted by <code>claude-code-publisher</code>, local <code>/code-review</code> runs follow the <code>REVIEW.md</code> file at the root of the repository’s default branch. If your new rule exists only on your feature branch, the local review will still follow the version on the default branch. <a href="https://github.com/anthropics/claude-code/releases/tag/v2.1.333">Release notes</a></p>

<p lang="zh-CN">如果团队经常漏查数据库迁移是否有回滚方案，可以把这条要求加进根目录的 <code>REVIEW.md</code>，并合入默认分支。以后遇到本地审查没体现刚改的要求，先核对默认分支里的文件，再排查提示词。</p>

<p lang="en">If your team often forgets to check whether database migrations have a rollback plan, add that requirement to the root <code>REVIEW.md</code> and merge it into the default branch. If a local review misses a rule you just edited, check the file on the default branch before troubleshooting the prompt.</p>
