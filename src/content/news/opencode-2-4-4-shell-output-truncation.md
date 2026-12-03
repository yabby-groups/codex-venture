---
category: "coding"
summaryEn: "Truncated shell output now keeps both ends, and `fullOutputPath` points to the complete log. The saved file stays available when the command ages out of history."
summaryZh: "长 shell 输出截断时会留下首尾，中间省略的内容可以通过 `fullOutputPath` 回查。旧命令移出记录时，已保存的日志文件也会保留。"
tags: ["opencode", "shell", "logs"]
titleEn: "OpenCode 2.4.4 keeps the tail of truncated logs and saves the full output"
titleZh: "OpenCode 2.4.4 截断日志时保留末尾，完整输出也能回查"
editorial: {"score": 78, "tier": "standard", "audience": "core"}
published: "2026-12-03T10:00:02+08:00"
sources: [{"title": "v2.4.4", "url": "https://github.com/anomalyco/opencode/releases/tag/v2.4.4"}]
---
<p lang="zh-CN">构建失败的报错如果落在日志末尾，OpenCode 截断长输出后也能保留这部分。12 月 3 日发布的 OpenCode 2.4.4 会同时保留 shell 输出的开头和结尾。排查失败时，可以先从开头确认命令进入了哪个阶段，再到末尾找报错。</p>

<p lang="en">When a build error lands at the end of a long log, it can survive truncation in OpenCode 2.4.4. The December 3 release keeps both the start and end of long shell output. You can check the opening lines for the build stage and scan the tail for the error.</p>

<p lang="zh-CN">需要查看中间的输出时，可以从 shell 结果的 <code>fullOutputPath</code> 字段找到保存的完整日志。这个字段原名 <code>outputPath</code>，有脚本读取旧字段的话，升级时也要改。发布说明还确认，旧命令移出记录时，已保存的输出文件会保留。</p>

<p lang="en">If you need the lines in the middle, the shell result’s <code>fullOutputPath</code> field points to the saved full log. The field was previously called <code>outputPath</code>, so update scripts that read the old name. The release notes also confirm that saved output files are kept when older commands are evicted from history.</p>
