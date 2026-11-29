---
category: "coding"
summaryEn: "TestFly Studio stores AI-generated browser action plans in a project file. Java test maintainers can inspect the saved steps and invalidate outdated plans after a page redesign."
summaryZh: "TestFly Studio 把 AI 生成的浏览器动作计划存进项目文件。维护 Java 回归测试时，可以在页面改版后检查已存步骤，并作废过时的计划。"
tags: ["testfly", "java", "vs-code", "browser-testing"]
titleEn: "TestFly Studio lets you inspect the browser steps behind a one-line test"
titleZh: "一句话写的浏览器测试，TestFly Studio 让你查到背后的操作步骤"
type: "insights"
version: "1.2.0"
verified: "2026-11-29"
status: "current"
tested: false
editorial: {"score": 70, "tier": "standard", "audience": "core"}
published: "2026-11-29T14:34:05+08:00"
sources: [{"title": "TestFly — AI Test Automation Studio", "url": "https://open-vsx.org/extension/testfly/testfly-vscode"}, {"title": "Extension README", "url": "https://open-vsx.org/api/testfly/testfly-vscode/1.2.0/file/readme.md"}]
---
<p lang="zh-CN">在 Java 浏览器回归测试里，一句 <code>act("Goal")</code> 背后有哪些操作，可以从项目里的缓存查起。按 TestFly Studio 1.2.0 的发布者文档，生成的动作计划保存在 <code>.testfly/action-cache.json</code>，VS Code 扩展的 Action Cache Explorer 可以查看计划，也可以将缓存作废。页面改版后，如果怀疑旧步骤已经不适用，可以先从面板检查已存的计划。</p>

<p lang="en">In a Java browser regression test, the project’s cache gives you a place to look up the steps behind an <code>act("Goal")</code> call. According to the publisher’s documentation for TestFly Studio 1.2.0, generated action plans are stored in <code>.testfly/action-cache.json</code>. The VS Code extension’s Action Cache Explorer lets you inspect those plans and invalidate cached ones. After a page redesign, you can start there if you suspect the old steps no longer fit.</p>

<p lang="zh-CN">如果 TestFly 生成了修改测试代码的补丁，扩展另有一个差异视图，可在应用前检查改动。Open VSX 将 1.2.0 的发布日期记为 2026 年 10 月 10 日。本文依据发布者文档，尚未实测缓存命中时是否每次都会走同一路径，也未验证缓存作废后的行为。<a href="https://open-vsx.org/api/testfly/testfly-vscode/1.2.0/file/readme.md">版本文档</a> · <a href="https://open-vsx.org/extension/testfly/testfly-vscode">Open VSX 扩展页</a></p>

<p lang="en">If TestFly generates a patch to the test code, a separate diff view lets you review the changes before applying them. Open VSX dates version 1.2.0 to October 10, 2026. This write-up is based on the publisher’s documentation. We haven’t tested whether cache hits always produce the same browser path or what happens after a plan is invalidated. <a href="https://open-vsx.org/api/testfly/testfly-vscode/1.2.0/file/readme.md">Version documentation</a> · <a href="https://open-vsx.org/extension/testfly/testfly-vscode">Open VSX listing</a></p>
