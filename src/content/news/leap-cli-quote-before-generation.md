---
category: "open-source"
summaryEn: "Leap CLI documents a quote-first flow and requires a USD cap for non-interactive paid commands."
summaryZh: "Leap CLI 的文档规定付费命令先报价，非交互运行时须指定美元支出上限。"
tags: ["leap-cli", "generative-ai", "cost-control"]
titleEn: "Leap CLI asks scripts to cap spending before generation"
titleZh: "Leap CLI 要求脚本在生成前设定支出上限"
editorial: {"score": 65, "tier": "standard", "audience": "core"}
published: "2026-12-27T08:00:27+08:00"
sources: [{"title": "leap-ai/cli", "url": "https://github.com/leap-ai/cli"}]
---
<p lang="zh-CN">2026 年 12 月 25 日出现的 <a href="https://github.com/leap-ai/cli">Leap CLI</a> 为脚本调用 Leap API 的付费生成模型提供了一套报价流程：项目文档称，每条付费命令都会先请求报价；非交互运行必须同时提供 <code>--yes</code> 和 <code>--max-usd</code> 金额上限，并在执行前检查上限。这让自动化脚本可以事先限定单次调用的报价，减少意外支出的风险。</p>

<p lang="en"><a href="https://github.com/leap-ai/cli">Leap CLI</a>, which appeared on December 25, 2026, documents a quoting flow for scripts that call paid generation models through the Leap API. The project says every paid command requests a quote first; non-interactive runs require both <code>--yes</code> and a <code>--max-usd</code> cap, which is checked before execution. This gives an automated script a way to limit the quoted cost of an individual call and reduce the risk of unexpected spending.</p>

<p lang="zh-CN">交互式终端则会显示美元报价及可能的临时预授权，再要求用户确认。这个 Leap API 官方命令行工具的 README 称，它支持发现图像、视频、音频和 3D 模型并下载生成结果，需要 Node.js 20 或更高版本。报价与上限机制是项目文档中的说明，本站未通过付费调用验证。</p>

<p lang="en">In an interactive terminal, the tool displays the USD quote and any temporary hold before asking for confirmation. The README for this official Leap API command-line tool says it can discover image, video, audio and 3D models and download generated results; it requires Node.js 20 or later. The quoting and cap mechanisms are documented claims, and we have not verified them through paid calls.</p>
