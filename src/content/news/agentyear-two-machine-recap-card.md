---
category: "coding"
summaryEn: "The documented render takes two existing JSON exports and produces one PNG. It needs a Chromium-based browser and can hide dollar amounts."
summaryZh: "用两份已有的 JSON 导出生成一张 PNG。渲染需要 Chrome、Edge 或 Chromium，出图时可隐藏美元金额。"
tags: ["coding-agents", "cli", "year-in-review"]
titleEn: "agentyear combines coding-agent activity from two computers into one recap card"
titleZh: "agentyear 把两台电脑的编码 Agent 记录合成一张年终卡"
blocks: [{"code": "npx agentyear render --from desktop=desktop.json --from laptop=laptop.json \\\n  --view persona --format story --theme receipt --hide-usd --out wrapped-2026.png", "file": "", "kind": "code", "language": "bash", "title": {"en": "Project README example for two exports", "zh": "项目 README 的双机导出示例"}}]
type: "open-source"
version: "Project README render example reviewed 2026-12-10"
verified: "2026-12-10"
status: "current"
tested: false
project: "f40cfd04b3205dc2e3cc296d506d666849a2c65373c783a3043a02e4bc7cef9c"
editorial: {"score": 70, "tier": "standard", "audience": "core"}
published: "2026-12-10T20:00:37+08:00"
sources: [{"title": "ValenFelizia/agentyear", "url": "https://github.com/ValenFelizia/agentyear"}]
---
<p lang="zh-CN">手上已有台式机和笔记本各一份编码 Agent 记录的 JSON 导出时，可以用 Valentin Felizia 的 agentyear 渲染成一张年终 PNG。README 的示例用两个 <code>--from</code> 分别传入两份文件，并用 <code>--hide-usd</code> 隐藏卡片上的美元金额。</p>

<p lang="en">If you already have JSON exports of coding-agent activity from a desktop and a laptop, Valentin Felizia’s agentyear can render them into a single year-end PNG. The README example passes each file with its own <code>--from</code> option and uses <code>--hide-usd</code> to hide dollar amounts on the card.</p>

<p lang="zh-CN">运行渲染的机器需要装有 Chrome、Edge 或 Chromium。示例从已有的 JSON 开始，本文未执行渲染。<a href="https://github.com/ValenFelizia/agentyear">agentyear 项目仓库</a></p>

<p lang="en">The machine rendering the card needs Chrome, Edge, or Chromium. The example starts with existing JSON exports, and we did not run the render. <a href="https://github.com/ValenFelizia/agentyear">agentyear repository</a></p>
