---
category: "coding"
summaryEn: "Driftwatch reads Git history and Claude conversation records to flag potentially weakened tests. Each flag gives reviewers a place to start checking the diff against the original request."
summaryZh: "Driftwatch 读取 Git 历史与 Claude 会话记录，标记可能被弱化的测试，方便合并前把断言改动与原始要求对照。"
tags: ["driftwatch", "claude-code", "git", "code-review"]
titleEn: "Driftwatch flags tests Claude Code may have weakened"
titleZh: "测试绿了，断言变弱了吗？Driftwatch 标记 Claude Code 改过的测试"
type: "open-source"
version: "README scope checked 2026-11-30"
verified: "2026-11-30"
status: "current"
tested: false
project: "ec691dd51e58a8526be3c3d1302a65fb18285b23d0966abd84cb2230903f1802"
editorial: {"score": 83, "tier": "standard", "audience": "core"}
published: "2026-11-30T09:46:19+08:00"
sources: [{"title": "jamesccupps/Driftwatch", "url": "https://github.com/jamesccupps/Driftwatch"}]
---
<p lang="zh-CN">Claude Code 改完功能，测试也全绿了，合并前还可以看一眼通过条件有没有变。比如，一条原本检查返回值的断言如果只剩下「没有抛异常」，同样的绿灯就少了一层保证。James Cupps 的 Driftwatch 把测试被弱化列为审查项，也会标记可能被悄悄覆盖的指令。</p>

<p lang="en">Claude Code has finished the change and the tests are green. Before merging, check whether the conditions for passing have changed. If an assertion used to check the return value and now only checks that nothing throws, the same green result tells you less. James Cupps’s Driftwatch flags potentially weakened tests and instructions that may have been silently overridden.</p>

<p lang="zh-CN">项目文档列出三类输入：Git 历史、Claude Code 会话日志和 claude.ai 聊天导出。拿到标记后，可以先在 Git diff 里看断言改了什么，再回到会话里核对原始验收要求。本文依据项目文档，检测准确率未经实测。项目采用 MIT 许可证，README 提供 Windows 下载入口。<a href="https://github.com/jamesccupps/Driftwatch">项目仓库</a></p>

<p lang="en">The documentation lists three inputs: Git history, Claude Code session logs, and claude.ai chat exports. When a flag comes up, check the Git diff for what changed in the assertion, then revisit the conversation for the original acceptance criteria. This account is based on the documentation, and we did not test detection accuracy. Driftwatch uses the MIT license, and its README links to a Windows download. <a href="https://github.com/jamesccupps/Driftwatch">Project repository</a></p>
