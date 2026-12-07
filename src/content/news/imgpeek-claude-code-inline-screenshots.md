---
category: "coding"
summaryEn: "The Rust tool uses the Kitty graphics protocol to show screenshots and video frames in the terminal. A full-window view helps when the inline image is too small."
summaryZh: "imgpeek 借助 Kitty 图形协议在终端里显示截图和视频帧。对话里的图太小，还可以切到全窗口查看。"
tags: ["claude-code", "terminal", "rust", "screenshots"]
titleEn: "imgpeek puts Claude Code screenshots right in the conversation"
titleZh: "imgpeek 把截图直接放进 Claude Code 对话里"
type: "insights"
version: "Repository README, verified 2026-12-07"
verified: "2026-12-07"
status: "current"
tested: false
editorial: {"score": 76, "tier": "standard", "audience": "core"}
published: "2026-12-07T16:04:41+08:00"
sources: [{"title": "Show HN: Imgpeek – images and video frames in your terminal and in Claude Code", "url": "https://github.com/danielyj147/imgpeek"}]
---
<p lang="zh-CN">让 Claude Code 给网页截图后，imgpeek 可以把图直接显示在对话里。项目 README 展示了同一段对话中的仪表盘截图和视频帧。做页面时，看到截图就能先检查布局和状态，省去拿着文件路径切到图片查看器的步骤。</p>

<p lang="en">When Claude Code takes a screenshot of a page, imgpeek can display it right in the conversation. The project README shows a dashboard screenshot and a video frame inline. For web work, that lets you check the layout and page state as soon as the screenshot appears, without opening the file in a separate viewer.</p>

<p lang="zh-CN">仓库把功能分成两部分。Claude Code 的改装提供 <code>show</code> 工具，小型 Rust 命令行程序通过 Kitty 图形协议绘制图片，因此要先确认终端支持该协议。图缩在对话里看不清时，README 给出的全窗口查看命令是 <code>/imgpeek-view</code>。这些用法来自项目文档，本文未运行验证。<a href="https://github.com/danielyj147/imgpeek">项目仓库</a></p>

<p lang="en">The repository has two pieces. A Claude Code mod supplies the <code>show</code> tool, and a small Rust CLI draws the image using the Kitty graphics protocol, so check that your terminal supports it. If the inline view is too small, the README lists <code>/imgpeek-view</code> for a full-window view. This write-up is based on the project documentation, without a hands-on run. <a href="https://github.com/danielyj147/imgpeek">Project repository</a></p>
