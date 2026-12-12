---
category: "coding"
summaryEn: "ElliLabs found four empty posts eight days after its publishing jobs reported success. Add a public-page check that fails the job when the expected passage is missing."
summaryZh: "ElliLabs 的发布任务报了成功，八天后才发现四篇文章正文为空。给定时任务加一次公开页面回读，找不到预期段落就报错。"
tags: ["publishing", "automation", "agents"]
titleEn: "Check the public article body before your publishing agent reports success"
titleZh: "让发布 Agent 回读公开页面，确认正文真的上线"
blocks: [{"kind": "notice", "text": {"en": "Before enabling the check on a schedule, try it on a test page with the expected title and an empty body. The job should fail. Add the expected paragraph and run the check again. It should pass.", "zh": "把检查接入定时任务前，先用一个标题正确、正文为空的测试页面跑一遍，任务应报错。再补上预期段落重跑，任务应通过。"}, "title": {"en": "Test the empty-body case", "zh": "先测一次空正文"}}]
type: "workflows"
version: "Public blog publishing workflows, based on ElliLabs’ 2026-12-12 write-up"
verified: "2026-12-13"
status: "current"
tested: false
editorial: {"score": 81, "tier": "standard", "audience": "core"}
published: "2026-12-13T00:02:43+08:00"
sources: [{"title": "Your agent said \"done\". The page was empty.", "url": "https://dev.to/fred_choi_d81cee4db63502b/your-agent-said-done-the-page-was-empty-33mp"}]
---
<p lang="zh-CN">四篇文章在两个博客上线后，标题、标签和分类都在，正文却一个字也没有。ElliLabs 在 12 月 12 日的自述中写道，发布任务每次都报成功，八天后才在周检中打开公开页面确认问题。最早的线索是订阅摘要只有 51 个字符。据 ElliLabs 复盘，发布脚本直接填入正文，没有触发托管编辑器用来识别内容改动的输入事件。<a href="https://dev.to/fred_choi_d81cee4db63502b/your-agent-said-done-the-page-was-empty-33mp">ElliLabs 的发布事故复盘</a></p>

<p lang="en">Four posts went live across two blogs with their titles, tags, and categories intact and zero characters of body text. In a December 12 write-up, ElliLabs reported that every publishing job had returned success. A weekly check opened the public pages eight days later. The first clue was a feed description just 51 characters long. ElliLabs traced the failure to a script that filled in the body without firing the input event the hosted editor used to detect changes. <a href="https://dev.to/fred_choi_d81cee4db63502b/your-agent-said-done-the-page-was-empty-33mp">ElliLabs’ account of the incident</a></p>

<p lang="zh-CN">给现有发布任务加一道检查。发布前，从本次待发正文里选一段有辨识度的可见文字，避开标题和固定页脚。保存后，用未登录的会话打开读者访问的公开 URL，按站点模板定位正文容器。在容器内读取可见文本，统一空白后检查预期文字是否出现。即使页面返回 HTTP 200，容器缺失、正文为空或找不到预期文字，都应让任务以失败结束。</p>

<p lang="en">Add a check to the end of the publishing job. Before publishing, pick a distinctive passage from the body you intend to send. Choose text that won’t also appear in the title or boilerplate footer. After saving, open the reader-facing URL in a signed-out session and locate the article body using the site’s template. Read the visible text inside that container, normalize whitespace, and look for the expected passage. Fail the job if the container is missing, the body is empty, or the passage is absent, even if the page returns HTTP 200.</p>

<p lang="zh-CN">如果站点要等构建或缓存刷新才会展示新内容，就给回读设一个有限的重试窗口。到期仍失败时，在日志里写下公开 URL，并标明是页面打不开、找不到正文容器，还是正文缺少预期文字。如果任务还会发社交预告，就把预告放在回读通过之后。单段匹配能抓住这次的空正文故障，文章其余部分仍需另行校验。</p>

<p lang="en">If a build or cache refresh delays the public update, give the check a bounded retry window. If it still fails at the deadline, log the public URL and say whether the page was unreachable, the body container was missing, or the expected text was absent. If the same job sends a social announcement, put that step after the check passes. Matching one passage catches the empty-body failure described here. Checking the rest of the article takes a separate assertion.</p>
