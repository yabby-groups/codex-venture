---
category: "coding"
summaryEn: "Index chapter titles and summaries with SQLite FTS5, then use each match’s start time to open the lesson. A small set of real queries can show where you need transcripts."
summaryZh: "用 SQLite FTS5 搜章节标题和摘要，再用起始秒数跳转播放。拿真实课题试搜，就能看出哪些内容需要补上逐字稿索引。"
tags: ["sqlite", "fts5", "video-search"]
titleEn: "Use chapter search to open a video lesson at the right moment"
titleZh: "用章节搜索，让课程视频从命中的那一刻播起"
type: "workflows"
version: "Timestamped video chapters · SQLite FTS5 · hls.js"
verified: "2026-12-05"
status: "current"
tested: false
editorial: {"score": 80, "tier": "standard", "audience": "core"}
published: "2026-12-05T08:04:17+08:00"
sources: [{"title": "Search a course library and land on the right minute, using AI chapters and SQLite", "url": "https://dev.to/masonwritescode/search-a-course-library-and-land-on-the-right-minute-using-ai-chapters-and-sqlite-3ocd"}]
---
<p lang="zh-CN">在课程库里搜「时钟偏差」，点开结果就能从讲这段的地方播放。Mason K 的示例把每个章节当作一条搜索记录，用 SQLite 的 FTS5 全文索引查章节标题和摘要，再把命中章节的起始秒数交给播放器。第 270 秒开始的章节，对应的链接就是 /watch/&lt;mediaId&gt;?t=270。<a href="https://dev.to/masonwritescode/search-a-course-library-and-land-on-the-right-minute-using-ai-chapters-and-sqlite-3ocd">Mason K 的实现示例</a></p>

<p lang="en">Search a course library for “clock skew” and the result can open the lesson where that topic starts. In Mason K’s example, each chapter is a search record. SQLite’s FTS5 full-text index searches chapter titles and summaries, and the result passes the chapter’s start time to the player. A chapter that starts at second 270 gets a link like /watch/&lt;mediaId&gt;?t=270. <a href="https://dev.to/masonwritescode/search-a-course-library-and-land-on-the-right-minute-using-ai-chapters-and-sqlite-3ocd">Mason K’s implementation example</a></p>

<p lang="zh-CN">如果手头已有带时间戳的章节，可以从索引这一步开始。每段保留视频 ID、起止时间、标题和摘要，把起始时间统一成秒。搜索结果带回视频 ID 和起始秒数，播放页读取链接里的 t。原文用 FastPix 在上传后生成章节，并通过通知把章节送入索引，用 hls.js 的 startPosition 接收起播位置。</p>

<p lang="en">If you already have timestamped chapters, start at the index. Keep the video ID, start and end times, title, and summary for each chapter, with the start time expressed in seconds. Return the video ID and start time in the search result, then read t on the watch page. In the author’s setup, FastPix generates chapters after upload and a webhook feeds them into the index. The player uses hls.js’s startPosition to set the starting point.</p>

<p lang="zh-CN">先挑几个学员真会搜的术语，逐个确认能否命中章节、点开后是否落在合适的位置。术语只出现在讲解里时，标题和摘要组成的索引可能漏掉它。如果这类漏搜经常发生，再用同一批查询评估加入带时间戳的逐字稿值不值得。这里的检查来自原文方案，未在实际课库中运行。</p>

<p lang="en">Start with terms learners actually search for. Check both whether the right chapter appears and whether the link lands at a useful point. A term spoken in the lesson can be missed when the title and summary omit it. If those misses are common, reuse the same queries to assess whether adding timestamped transcripts is worth the work. These checks are derived from the published design and have not been run against a course library for this article.</p>
