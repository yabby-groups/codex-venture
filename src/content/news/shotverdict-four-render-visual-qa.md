---
category: "open-source"
summaryEn: "ShotVerdict describes a four-render check for mobile and desktop pages in light and dark themes, with baseline support for CI."
summaryZh: "ShotVerdict 提供手机、桌面与明暗主题的四次渲染检查，并支持在 CI 中使用基线处理新增问题。"
tags: ["visual-qa", "frontend", "ai-coding"]
titleEn: "ShotVerdict checks AI-built pages across four screen and theme combinations"
titleZh: "一张截图不够：ShotVerdict 用四种组合检查 AI 页面"
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2027-01-01T08:00:41+08:00"
sources: [{"title": "hidecard/shotverdict", "url": "https://github.com/hidecard/shotverdict"}]
---
<p lang="zh-CN">检查 AI 写出的页面时，一张桌面截图很容易漏掉手机布局或深色主题的问题。<a href="https://github.com/hidecard/shotverdict">ShotVerdict</a> 的 README 提供了一个本地检查入口：对页面执行一次检查，生成手机、桌面与明暗主题交叉组合的四次渲染，用于发现溢出、裁切、对比度和触控目标等问题。</p>

<p lang="en">A desktop screenshot can miss problems in a mobile layout or dark theme. The <a href="https://github.com/hidecard/shotverdict">ShotVerdict</a> README describes a local check that renders a page four ways: phone and desktop, each in light and dark mode. It is designed to flag issues including overflow, clipping, contrast and tap targets.</p>

<p lang="zh-CN">项目要求 Node.js 18 或更新版本。README 还介绍了在 CI 中记录基线、只让新增发现导致检查失败，以及为单项忽略填写理由的做法。本文依据 README 整理，未实际运行该工具；项目展示的输出来自故意设置了缺陷的演示页面，实际页面上的发现仍需人工判断。</p>

<p lang="en">The project requires Node.js 18 or later. Its README also describes recording a baseline so CI fails only on new findings, and requiring a reason when ignoring an individual finding. This article is based on the README; we did not run the tool. The example output comes from a deliberately broken demo page, and findings on a real page still need human judgment.</p>
