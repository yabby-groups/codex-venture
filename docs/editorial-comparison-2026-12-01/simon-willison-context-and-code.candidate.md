---
titleZh: Simon Willison 如何用上下文带 AI 写代码
titleEn: How Simon Willison uses context to write code with AI
summaryZh: Willison 先验收 JSON，再让 Claude Code 生成网页。一个数据结构示例和一处提交记录的显示错误，说明他怎样分步检查、补充要求。
summaryEn: Willison checked the JSON before asking Claude Code to build the
  page. A concrete data example and one misrendered commit history show how he
  steered the work in small steps.
type: stories
category: coding
published: "2026-11-24T22:00:00+08:00"
verified: "2026-11-24"
version: 2025-03-11 account
status: current
tested: false
tags:
  - ai-practice
  - simon
sources:
  - title: How Simon Willison uses context to write code with AI – primary reference
    url: https://simonwillison.net/2025/Mar/11/using-llms-for-code/
updated: "2026-12-01"
---
<p lang="zh-CN">Claude Code 第一次生成工具索引时，把 ocr.html 的多次提交挤在了同一个区块里，只有第一条有独立标题和链接。Simon Willison 在 2025 年 3 月 11 日的自述里写道，他直接拿这个页面举例，要求每次提交单独显示，各自带链接和格式化后的日期，时间还要精确到分钟。据他描述，下一轮就修好了这个问题。</p>

<p lang="en">In the first tools index Claude Code generated, several commits for ocr.html ended up in one block, with only the first getting its own heading and link. In his March 11, 2025 account, Simon Willison describes pointing to that page and asking for a separate block for each commit, with its own link and a timestamp that included hours and minutes. He reports that the next iteration fixed it.</p>

<p lang="zh-CN">在生成页面之前，Willison 先让 Claude Code 写一个 Python 脚本，从工具仓库的 Git 提交记录里提取链接，输出 JSON。发现链接被截断后，他补充了提取规则。后来他又想保留完整的提交消息，就给出新的 JSON 结构示例，标明提交哈希、消息、日期和链接各放在哪里。他检查了 JSON 输出，确认符合预期后，才让模型写第二个脚本，把这份数据转成 HTML。</p>

<p lang="en">Before generating the page, Willison asked Claude Code to write a Python script that pulled links from the tools repository’s Git history and saved them as JSON. When it returned partial URLs, he clarified where a URL should end. He then decided to keep the full commit messages and supplied a revised JSON example showing where the hashes, messages, dates, and links should go. Once the JSON looked right to him, he asked for a second script to turn it into HTML.</p>

<p lang="zh-CN">Willison 说，他当时只检查了提取脚本的输出，没看脚本源码。到了 GitHub Pages 部署这一步，他另开了一个 Claude Code 会话，重新交代两个脚本的运行顺序，以及生成文件应在构建时发布的要求。由于不熟悉自定义构建，他更仔细地盯着模型的操作，还留意到配置里一个容易漏掉的细节：提取脚本要读完整的 Git 历史。他记录的约 17 分钟和 0.61 美元 API 费用只对应最初制作索引页的会话，部署是后续工作。<a href="https://simonwillison.net/2025/Mar/11/using-llms-for-code/">Willison 的原文</a></p>

<p lang="en">Willison says he inspected the extraction script’s output without reading its source. For the GitHub Pages deployment, he opened a fresh Claude Code session and spelled out the order of the two scripts and which generated files the build should publish. He followed this part more closely because the custom build setup was unfamiliar to him. One detail caught his eye: the extraction script needed the full Git history. The roughly 17 minutes and $0.61 in API charges he reports cover the initial session that produced the index page. Deployment came afterward. <a href="https://simonwillison.net/2025/Mar/11/using-llms-for-code/">Willison’s original account</a></p>
