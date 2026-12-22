---
category: "coding"
summaryEn: "A job-search agent’s creator found high scores on stale listings and low scores on roles he ultimately applied for. His response: verify the opening before tailoring a résumé."
summaryZh: "求职代理的作者发现，过期职位可能得高分，最终申请的职位反而得低分。他因此先核实招聘状态，再决定是否修改简历。"
tags: ["job-search", "agents", "workflow"]
titleEn: "Check the job is still open before trusting its match score"
titleZh: "职位匹配分数再高，也先确认岗位还开放"
type: "workflows"
version: "作者于 2026-12-21 发表的个人使用记录"
verified: "2026-12-22"
status: "current"
tested: false
editorial: {"score": 67, "tier": "standard", "audience": "core"}
published: "2026-12-22T08:07:20+08:00"
sources: [{"title": "I built an agent that finds jobs, adapts my resume and applies with my approval", "url": "https://dev.to/jose15000/i-built-an-agent-that-finds-jobs-adapts-my-resume-and-applies-with-my-approval-7da"}]
---
<p lang="zh-CN">职位匹配分数可以帮你缩小搜索范围，但改简历前仍要确认岗位是否开放。LioApply 的作者 José Henrique Oliveira de Carvalho 在自己的求职过程中发现，两个获得 95 分的职位分别已经关闭和发布约八个月；另有两个后来确认申请的职位只得了 8 分和 4 分。</p>

<p lang="en">A job-match score can narrow a search, but check that a role is still open before tailoring your résumé. LioApply creator José Henrique Oliveira de Carvalho reports that two listings scored 95 even though one was closed and the other was about eight months old. Two roles that became confirmed applications scored just 8 and 4.</p>

<p lang="zh-CN">作者说，分类器评估的是职位文本，并不知道公司是否仍在招聘。他的做法是把分数当作线索，先到官方招聘渠道核实职位状态，再决定是否针对职位修改简历。作者介绍，LioApply 在本机运行，可搜索配置的来源、去重、按个人资料分类并调整简历；自动申请仍是他希望完善的功能，并需本人批准。这些结果来自作者的个人经历，不能推断工具的整体准确率。</p>

<p lang="en">The classifier scores the listing’s text; it does not know whether the company is still hiring, Carvalho explains. He treats the score as a lead, checks the official hiring channel, and then decides whether to tailor his résumé. He describes LioApply as a locally run tool that searches configured sources, removes duplicates, classifies roles against a profile, and adapts a résumé. Applying is a feature he is still working to improve and requires his approval. These examples come from his own search and do not establish the tool’s overall accuracy.</p>
