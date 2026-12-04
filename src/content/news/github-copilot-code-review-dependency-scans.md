---
category: "coding"
summaryEn: "GitHub now offers separate vulnerability and license scans in Copilot code review. Both use extra AI credits, and teams enforcing their own license policy still need the dedicated compliance check."
summaryZh: "Copilot 代码审查新增可独立开启的漏洞和许可证扫描，两项都会增加 AI credits 用量。需要执行企业自定许可证政策的团队仍需使用专用合规检查。"
tags: ["github-copilot", "code-review", "dependencies"]
titleEn: "Copilot can flag risky dependencies in PRs for extra AI credits"
titleZh: "Copilot 能在 PR 里提示依赖风险，两项扫描都额外消耗 AI credits"
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2026-12-04T08:10:23+08:00"
sources: [{"title": "Copilot code review: Dependency vulnerability and license compliance scans", "url": "https://blog.github.com/changelog/2026-12-03-copilot-code-review-dependency-scans"}]
---
<p lang="zh-CN">GitHub 于 2026 年 12 月 3 日为 Copilot 代码审查推出两项公开预览。仓库可以让 Copilot 在新增或更新依赖的 PR 里评论已知漏洞和许可证问题。两项扫描默认关闭，可分别开启，开启后会增加审查消耗的 AI credits。</p>

<p lang="en">GitHub launched two public-preview scans for Copilot code review on December 3, 2026. Repositories can use them to surface known vulnerabilities and license issues in pull requests that add or update dependencies. Both scans are off by default, can be enabled separately, and increase the AI credits used by a review.</p>

<p lang="zh-CN">如果维护者想在合并前直接从 PR 评论里看到修复版本，可以考虑开启漏洞扫描。它匹配 GitHub Advisory Database 中经 GitHub 审核的公告，评论会列出公告及其严重程度，有修复版本时也会给出首个修复版本。低严重度公告会被省略。</p>

<p lang="en">The vulnerability scan is worth considering if maintainers want to see which version fixes an issue directly in the PR. It matches dependencies against advisories reviewed by GitHub in the GitHub Advisory Database. Comments identify the advisories and their severity and give the first patched version when available. The scan omits low-severity advisories.</p>

<p lang="zh-CN">许可证扫描用内置清单检查依赖，遇到清单之外的许可证才会评论，缺少许可证信息的包会被跳过。需要按企业自己的许可证政策卡住合并时，GitHub 指向专门的开源许可证合规检查。分支规则集要求合并前取得该检查结果时，Copilot 的许可证扫描会跳过该分支。</p>

<p lang="en">The license scan comments when a dependency’s license falls outside a built-in list and skips packages with missing license information. For teams that need to enforce their own license policy at merge time, GitHub points to its dedicated open source license compliance check. Copilot skips its license scan on branches where a ruleset requires that check’s results before merging.</p>

<p lang="zh-CN">Copilot Pro、Pro+、Max、Business 和 Enterprise 可使用这两项预览。在组织或仓库的 Settings → Copilot → Code review 中可分别打开两个开关，仓库设置优先于组织默认值。<a href="https://blog.github.com/changelog/2026-12-03-copilot-code-review-dependency-scans">GitHub 更新日志</a></p>

<p lang="en">The previews are available on Copilot Pro, Pro+, Max, Business, and Enterprise. The switches are under Settings → Copilot → Code review at the organization or repository level. A repository’s setting overrides its organization’s default. <a href="https://blog.github.com/changelog/2026-12-03-copilot-code-review-dependency-scans">GitHub changelog</a></p>
