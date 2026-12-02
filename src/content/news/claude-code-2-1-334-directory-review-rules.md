---
category: "coding"
summaryEn: "Local `/code-review` now follows `REVIEW.md` files in directories above committed changes, so teams can keep subsystem-specific checks close to the code."
summaryZh: "本地 `/code-review` 会读取已提交改动上层目录中的 `REVIEW.md`，同一仓库可以在各子系统目录里维护各自的审查要求。"
tags: ["claude-code", "code-review", "monorepo"]
titleEn: "Claude Code 2.1.334 adds directory-level rules to local code review"
titleZh: "Claude Code 2.1.334 支持按目录写本地代码审查规则"
editorial: {"score": 78, "tier": "standard", "audience": "core"}
published: "2026-12-02T10:00:32+08:00"
sources: [{"title": "v2.1.334", "url": "https://github.com/anthropics/claude-code/releases/tag/v2.1.334"}]
---
<p lang="zh-CN">Anthropic 在 12 月 1 日发布的 Claude Code v2.1.334 中，让本地 <code>/code-review</code> 也遵循已提交改动上层目录中的 <code>REVIEW.md</code>。如果支付代码和营销页面放在同一个仓库，团队可以把付款重试时的重复扣款检查写在支付目录，把文案和链接检查写在营销目录。</p>

<p lang="en">In Claude Code v2.1.334, released December 1, Anthropic made local <code>/code-review</code> follow <code>REVIEW.md</code> files in directories above a committed change. In a repository that holds both payment code and marketing pages, the payments directory can carry a check for duplicate charges on retries, while the marketing directory can carry checks for copy and links.</p>

<p lang="zh-CN">迁移审查清单时，可以先提交一笔只涉及单个子系统的小改动，再运行本地 <code>/code-review</code>，观察反馈是否体现该目录的要求。如果父子目录都设有规则，并且写法有冲突，需要单独验证这种情况。<a href="https://github.com/anthropics/claude-code/releases/tag/v2.1.334">官方发布说明</a></p>

<p lang="en">To check the setup before moving more of your checklist, commit a small change in one subsystem and run <code>/code-review</code> locally. Look for feedback that reflects that directory’s instructions. If parent and child directories contain conflicting rules, test that case separately. <a href="https://github.com/anthropics/claude-code/releases/tag/v2.1.334">Official release notes</a></p>
