---
category: "image"
summaryEn: "Describe a look to Claude Code or Codex, then preview it on a RAW file rendered by the camera before saving the recipe. The author tested the setup on X100VI firmware 1.31."
summaryZh: "向 Claude Code 或 Codex 描述色调，让相机用自己拍的 RAW 出样片，满意后再存入自定义设置。作者记录的测试固件为 1.31。"
tags: ["fujifilm-x100vi", "claude-code", "codex", "photography"]
titleEn: "Try a film recipe on your own RAW file, right on the Fujifilm X100VI"
titleZh: "让富士 X100VI 用自己的 RAW 先试一张胶片配方"
type: "insights"
version: "Fujifilm X100VI firmware 1.31 (author-tested)"
verified: "2026-12-07"
status: "current"
tested: false
editorial: {"score": 77, "tier": "standard", "audience": "core"}
published: "2026-12-07T16:04:41+08:00"
sources: [{"title": "Show HN: A CLI and agent skill that writes film recipes to a Fujifilm X100VI", "url": "https://github.com/volodymyrsmirnov/x100vi-skill"}]
---
<p lang="zh-CN">拿一张自己拍的 RAW，描述想要的胶片色调，再让富士 X100VI 用机内处理器出一张样片。Volodymyr Smirnov 的 x100vi-skill 把这几步接了起来。Claude Code 或 Codex 调用项目的命令行工具，经 USB 让相机按配方生成预览。看中哪套配方，再把它写入机身的 C1–C7 自定义设置。</p>

<p lang="en">Start with a RAW file you shot, describe the film look you want, and let the Fujifilm X100VI render a sample with its own processor. Volodymyr Smirnov’s x100vi-skill connects those steps. Claude Code or Codex drives the project’s command-line tool, which sends the recipe to the camera over USB for a preview. Once you like a recipe, you can save it to one of the camera’s C1–C7 custom settings.</p>

<p lang="zh-CN">接线前有一步得在机身上做。README 说明，USB 模式须提前手动设置，接上后无法通过 USB 切换。线缆也须支持 USB-C 数据传输。作者记录的测试机型是 X100VI，固件为 1.31。本文依据项目文档，未上机试用。<a href="https://github.com/volodymyrsmirnov/x100vi-skill">项目仓库</a></p>

<p lang="en">There’s one step to do on the camera before plugging it in. The README says to set the USB mode by hand because the tool can’t switch it over USB. You’ll also need a USB-C data cable. Smirnov documents testing on the X100VI with firmware 1.31. This write-up is based on the project documentation, without a hands-on camera test. <a href="https://github.com/volodymyrsmirnov/x100vi-skill">Project repository</a></p>
