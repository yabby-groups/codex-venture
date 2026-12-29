---
category: "coding"
summaryEn: "A job-search MCP describes querying employer boards directly, with posting dates when available and coverage limited to its bundled employer list."
summaryZh: "这个求职 MCP 根据项目说明直接查询雇主招聘页面；日期取决于页面是否提供，覆盖范围取决于内置雇主名单。"
tags: ["mcp", "job-search", "claude", "cursor"]
titleEn: "A job-search MCP reads employer boards directly"
titleZh: "让 AI 直接查询雇主招聘页面，按发布日期找职位"
type: "insights"
version: "README accessed 2026-12-29"
verified: "2026-12-29"
status: "current"
tested: false
editorial: {"score": 72, "tier": "standard", "audience": "core"}
published: "2026-12-29T08:07:57+08:00"
sources: [{"title": "Show HN: I built an MCP that finds jobs before Google and LinkedIn", "url": "https://github.com/elearningplugins/briansjobsearch-mcp"}]
---
<p lang="zh-CN">求职时，可以让 AI 助手按远程办公、地区和发布时间筛选职位。Brian Batt 的 <a href="https://github.com/elearningplugins/briansjobsearch-mcp">briansjobsearch-mcp</a> 项目说明称，这个免费 MCP 服务器和命令行工具直接读取雇主的招聘系统，包括 Greenhouse、Lever、Ashby 和 Workday；雇主页面提供发布日期时，工具也会报告该日期。</p>

<p lang="en">A job seeker can ask an AI assistant to filter openings by remote status, location and posting date. Brian Batt’s <a href="https://github.com/elearningplugins/briansjobsearch-mcp">briansjobsearch-mcp</a> describes itself as a free MCP server and command-line tool that reads employer hiring systems directly, including Greenhouse, Lever, Ashby and Workday. It reports a posting date when the employer’s board supplies one.</p>

<p lang="zh-CN">README 给出的例子是向 Claude 或 Cursor 描述美国远程 QA 管理岗位和所需时间范围。雇主名单随软件包提供，所以查询范围受这份名单限制；没有发布日期的招聘页面也无法提供这一筛选依据。项目需要 Node.js 20.18.1 或更新版本。这是对项目文档的介绍，本站未运行该工具，也未核实它是否比搜索引擎更早发现职位。</p>

<p lang="en">The README suggests asking Claude or Cursor for remote QA management roles in the United States within a chosen time window. The employer list ships with the package, so it limits the search’s coverage; a board without posting dates cannot provide that basis for filtering. The project requires Node.js 20.18.1 or later. This is a documentation review: we have not run the tool or verified whether it finds jobs before search engines do.</p>
