---
category: "agents"
summaryEn: "Browser Use adds an extra model call that can surface rejected inputs even in successful runs, giving form testers a place to look for friction hidden by retries."
summaryZh: "Browser Use 增加一次模型判读，成功提交的表单也能留下输入被拒的线索，方便测试人员追查被重试掩盖的问题。"
tags: ["browser-use", "browser-automation", "form-testing"]
titleEn: "Browser Use 1.0.5 can flag rejected inputs even when a form submits"
titleZh: "表单提交成功后，Browser Use 1.0.5 也能指出哪些输入曾被拒"
editorial: {"score": 85, "tier": "featured", "audience": "core"}
published: "2026-11-30T14:32:35+08:00"
sources: [{"title": "browser-use 1.0.5", "url": "https://github.com/browser-use/browser-use/releases/tag/1.0.5"}]
---
<p lang="zh-CN">Browser Use 1.0.5 会用额外一次模型调用判读运行结果。即使表单最终提交成功，判读也可能在 result.judgement 的 gotchas 字段里指出页面曾拒绝某种输入，例如电话号码必须写成 (###) ###-####。据 sarath-menon 于 11 月 14 日发布的说明，判读会参考运行轨迹，默认还会参考末尾截图和最终页面。<a href="https://github.com/browser-use/browser-use/releases/tag/1.0.5">发行说明</a></p>

<p lang="en">Browser Use 1.0.5 makes an extra model call to assess each run. Even when a form submits successfully, the gotchas field in result.judgement can flag input the page rejected along the way, such as a phone number that had to match (###) ###-####. According to the November 14 release notes published by sarath-menon, the judge uses the run trace and, by default, also sees the last screenshots and final page. <a href="https://github.com/browser-use/browser-use/releases/tag/1.0.5">Release notes</a></p>

<p lang="zh-CN">维护者对 13 次运行各判读三遍。有页面阻碍的 15 次判读全部记下了卡点，旧版为 6 次。页面顺利的 24 次判读里也有 2 次报告卡点。测试自家表单时，可以用 gotchas 找出值得回看轨迹的字段，再用最终页面上的提交回执核对任务是否完成。如果批量运行只需要回执，可以用 judge=False 省掉额外的模型调用。</p>

<p lang="en">The maintainers judged 13 runs three times each. The new version flagged friction in all 15 verdicts where the site pushed back, up from six before. It also flagged friction in two of the 24 verdicts for clean runs. When testing your own forms, use gotchas to find fields worth checking in the trace, then verify completion against the final page’s submission receipt. If receipts are all a batch needs, judge=False skips the extra model call.</p>
