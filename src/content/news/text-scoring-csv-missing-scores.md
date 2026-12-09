---
category: "coding"
summaryEn: "Give missing verdicts, scored word counts, and request errors their own columns so reviewers can sort real scores and trace missing results back to individual files."
summaryZh: "把缺分原因、实际评分词数和请求错误分列，复核者既能按真实分数排序，也能逐文件回查为什么没有结果。"
tags: ["csv", "api", "batch-processing"]
titleEn: "How to keep missing scores from becoming zeros in a CSV"
titleZh: "批量评分导出 CSV 时，怎么避免把缺分写成 0？"
blocks: [{"code": "file,score,label,reason,scored_words,error\nscored.txt,0,likely_human,,160,\nshort.txt,,,too_short,,\nretry.txt,,,,,network_error", "file": "scores-example.csv", "kind": "code", "language": "text", "title": {"en": "Illustrative rows for a zero score, no verdict, and a failed request", "zh": "示例行展示真实零分、无判定和请求失败"}}]
type: "workflows"
version: "2026-12-09 write-up and example CSV schema"
verified: "2026-12-10"
status: "current"
tested: false
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2026-12-10T00:03:21+08:00"
sources: [{"title": "Turning a folder of text files into one CSV of API scores: the columns I keep", "url": "https://dev.to/superlede/turning-a-folder-of-text-files-into-one-csv-of-api-scores-the-columns-i-keep-2f23"}]
---
<p lang="zh-CN">按分数从低到高排序时，把缺失值填成 0，会让没有拿到判定的文件和真正得了 0 分的文件排在一起。SuperLede 在 2026 年 12 月 9 日发表的批量评分记录里，为每个文件保留一行。示例服务给出的分数范围是 0 到 100，服务因文本过短而不给判定时，脚本把 <code>score</code> 留空，并在 <code>reason</code> 里写入 <code>too_short</code>。<a href="https://dev.to/superlede/turning-a-folder-of-text-files-into-one-csv-of-api-scores-the-columns-i-keep-2f23">原文</a></p>

<p lang="en">Sort scores from lowest to highest after filling blanks with zero, and files that received no verdict land alongside files that actually scored zero. In a December 9, 2026, write-up, SuperLede keeps one CSV row per file. The example service uses a 0–100 scale. When it returns no verdict because the text is too short, the script leaves <code>score</code> blank and puts <code>too_short</code> in <code>reason</code>. <a href="https://dev.to/superlede/turning-a-folder-of-text-files-into-one-csv-of-api-scores-the-columns-i-keep-2f23">Original write-up</a></p>

<p lang="zh-CN">接自己的评分服务时，先看一条原始响应再定表头。把服务返回的判定标签存进 <code>label</code>，把实际参与评分的词数存进 <code>scored_words</code>。按返回值填词数，缺失时留空。请求报错或本地文件读不出来，就把错误记进 <code>error</code>，这样复核者可以分别筛出服务给出的无判定原因和批处理失败。混合语言分别获得判定时，作者在同一个 <code>label</code> 单元格里为每个标签加上语言前缀。</p>

<p lang="en">When adapting the layout to your scoring service, inspect a raw response before settling on the headers. Copy the verdict label into <code>label</code> and the number of words the service actually scored into <code>scored_words</code>. Leave the count blank if the service omits it. Put request failures and unreadable files in <code>error</code> so reviewers can filter batch failures separately from the reasons the service withheld a verdict. If the service returns separate verdicts for different languages, SuperLede prefixes each label with its language in the same <code>label</code> cell.</p>
