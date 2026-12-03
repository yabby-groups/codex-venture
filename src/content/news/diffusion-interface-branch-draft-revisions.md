---
category: "coding"
summaryEn: "Diffusion Interface’s scripted demo shows how to branch two rewrites from the same draft and use a diff to catch changes you never asked for."
summaryZh: "用 Diffusion Interface 的网页演示从同一份底稿试两种改法，再用差异视图检查整页重写有没有动到已经定稿的句子。"
tags: ["writing", "agents", "version-history"]
titleEn: "Two AI rewrites, one shared draft"
titleZh: "让 AI 从同一份底稿改两版"
type: "insights"
version: "Project page and scripted demo, 2026-12-03"
verified: "2026-12-03"
status: "current"
tested: false
editorial: {"score": 80, "tier": "standard", "audience": "core"}
published: "2026-12-03T12:06:39+08:00"
sources: [{"title": "Show HN: Diffusion-interface – an agent skill for refining content iteratively", "url": "https://kikkupico.github.io/diffusion-interface"}]
---
<p lang="zh-CN">想给发布说明试两种写法，可以先保留同一份底稿。kikkupico 的 Diffusion Interface 把改稿请求放在页面上。批注可以指向某一段，但每次按下 ✦，Agent 都会重写整页。这让版本差异变得有用。你原本只想改 FAQ，打开 ± 就能检查已经定稿的句子有没有被顺手改掉。</p>

<p lang="en">If you want two takes on a release note, start both from the same draft. Kikkupico’s Diffusion Interface puts revision requests on the page itself. A comment can target one section, but pressing ✦ sends the whole page for a rewrite. That makes the diff useful. If you only asked for changes to the FAQ, open ± to see whether any approved wording changed along with it.</p>

<p lang="zh-CN">项目页用一份定价发布计划演示这个过程。按 ✦ 看第一轮修改，再从版本菜单回到共同底稿，用 ↻ 另开一支，最后用 ± 查看改动。演示里的改稿是预先写好的，适合用来熟悉分支和差异视图。按项目页的说明，实际使用时，技能会为当前项目启动一个本地 Python 服务，由你自己的 Agent 生成每一版。本文依据项目页整理。<a href="https://kikkupico.github.io/diffusion-interface">项目页与演示</a></p>

<p lang="en">The project page uses a pricing launch plan to show the sequence. Press ✦ for the first pass, return to the shared draft through the version menu, use ↻ to branch off for another take, and open ± to inspect the edits. The demo uses prewritten revisions so you can explore the branch history and diff view. In actual use, the project page says the skill starts a local Python server for the current project and your own agent writes each revision. This account is based on the project documentation. <a href="https://kikkupico.github.io/diffusion-interface">Project page and demo</a></p>
