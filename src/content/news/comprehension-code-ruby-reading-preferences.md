---
category: "open-source"
summaryEn: "A Ruby-focused project turns binary reading choices into guidance for coding agents and a matching RuboCop configuration."
summaryZh: "一个面向 Ruby 的项目用二选一问卷，将阅读偏好转成编码代理规则和配套的 RuboCop 配置。"
tags: ["ruby", "rubocop", "ai-coding", "code-review"]
titleEn: "Turn Ruby reading preferences into agent rules and lint checks"
titleZh: "把 Ruby 阅读偏好变成代理规则和代码检查"
type: "open-source"
version: "Ruby-first; README verified 2026-12-18"
verified: "2026-12-19"
status: "current"
tested: false
project: "325012f61c3adedba8bc88114454949ce901f88ffb8ba96c22ac6e7ed44a4bdd"
editorial: {"score": 68, "tier": "standard", "audience": "core"}
published: "2026-12-19T00:00:11+08:00"
sources: [{"title": "benjis/Comprehension-Code", "url": "https://github.com/benjis/Comprehension-Code"}]
---
<p lang="zh-CN">审查 AI 生成的 Ruby 代码时，个人阅读偏好可以同时进入写代码前的指令和写完后的检查。<a href="https://github.com/benjis/Comprehension-Code">Comprehension-Code</a> 的项目 README 称，它用二选一问卷收集这些偏好，生成供编码代理使用的 <code>ruby_implementation_policy.md</code>，以及用于捕捉风格偏离的 <code>.rubocop_personal.yml</code>。</p>

<p lang="en">Developers reviewing AI-generated Ruby can put their reading preferences into both instructions for the coding agent and checks on the resulting code. According to the <a href="https://github.com/benjis/Comprehension-Code">Comprehension-Code</a> README, a binary-choice questionnaire produces <code>ruby_implementation_policy.md</code> for the agent and <code>.rubocop_personal.yml</code> to catch style drift.</p>

<p lang="zh-CN">项目还提供导出选项，可在规则中加入正反代码示例。RuboCop 配置只覆盖检查器能够自动执行的规则；项目目前以 Ruby 为先，README 列出的环境要求包括 Ruby 3.4.13 和 Bundler，许可证为 MIT。这是基于项目文档的介绍，尚未运行验证。</p>

<p lang="en">The project also offers an export option that includes good and bad code examples with the rules. The RuboCop configuration covers only rules the linter can enforce automatically. The project currently focuses on Ruby; its README lists Ruby 3.4.13 and Bundler as requirements and identifies the license as MIT. This account is based on the project documentation; the tool has not been run for this article.</p>
