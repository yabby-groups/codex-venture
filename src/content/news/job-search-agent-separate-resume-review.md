---
category: "open-source"
summaryEn: "A Claude Code workflow separates résumé drafting from review and leaves approval to the applicant, while acknowledging that neither the review nor its scores are definitive."
summaryZh: "这套 Claude Code 工作流将简历草拟与审阅分开，并由求职者批准；作者也明确说明审阅和评分的局限。"
tags: ["claude-code", "agent"]
titleEn: "A second agent reviews the résumé, but the applicant has the final say"
titleZh: "让第二个 agent 审阅简历，最后由求职者拍板"
type: "insights"
version: "README，2026-12-28 核实"
verified: "2026-12-28"
status: "current"
tested: false
editorial: {"score": 69, "tier": "standard", "audience": "core"}
published: "2026-12-28T16:00:10+08:00"
sources: [{"title": "annnnn-v/job-search-agent", "url": "https://github.com/annnnn-v/job-search-agent"}]
---
<p lang="zh-CN">给职位改写简历时，<a href="https://github.com/annnnn-v/job-search-agent">Job Search Agent</a> 把草拟和审阅分给两个 Claude Code agent，最后由求职者批准，才保存简历。项目作者说，这套公开版本整理自自己的工作流：它分析职位描述、起草针对性简历，并跟踪申请。</p>

<p lang="en"> <a href="https://github.com/annnnn-v/job-search-agent">Job Search Agent</a> assigns résumé drafting and review to separate Claude Code agents, then asks the applicant to approve the résumé before it is saved. The author describes the public repository as a cleaned-up version of a personal workflow that analyzes job descriptions, drafts tailored résumés, and tracks applications.</p>

<p lang="zh-CN">这个分工值得借鉴，但不能替代事实核对。作者指出，审阅 agent 并非完全盲审，仍可能看到项目规则；模型给出的评分也不是实际招聘系统的结果。规则不能保证模型遵守，因此每份简历仍需要本人检查。仓库中的示例人物和公司均为虚构；以上是对项目文档的介绍，本站未运行该工作流。</p>

<p lang="en">The division of work is a useful idea, but the applicant still needs to verify the facts. The author notes that the reviewer is not fully blind and may see the project rules; model-generated scores are also not results from a real applicant tracking system. Rules cannot guarantee model behavior, so each résumé still needs a human check. The repository’s example person and company are fictional. This account is based on the project documentation; we did not run the workflow.</p>
