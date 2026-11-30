---
category: "open-source"
summaryEn: "Slipwing’s maintainer describes a way to use Chrome and a Windows app in one task while keeping your typing window in front. Here’s what to check on a test form."
summaryZh: "Slipwing 的维护者描述了一个把 Chrome 查找和 Windows 桌面录入串起来的办法。想知道前台能否继续打字，可以先用测试表单检查窗口焦点。"
tags: ["windows", "desktop-automation", "computer-use"]
titleEn: "Slipwing aims to fill Windows forms while you keep typing"
titleZh: "Slipwing 想让 Agent 在后台填 Windows 表单，你在前台继续打字"
type: "open-source"
version: "Windows repository documentation, 2026-11-30"
verified: "2026-11-30"
status: "current"
tested: false
project: "6548f5ea3af29c3823ffbdc52fd15707f44b392d5e8335f4e00d26f9a425aacd"
editorial: {"score": 75, "tier": "standard", "audience": "core"}
published: "2026-11-30T13:05:29+08:00"
sources: [{"title": "narmi924/slipwing", "url": "https://github.com/narmi924/slipwing"}]
---
<p lang="zh-CN">Slipwing 的 README 描述了一种 Windows 自动化场景：Agent 在 Chrome 里查到资料，再用同一段脚本把内容填入桌面应用。仓库维护者称，Slipwing 可以在非活动窗口里填写字段、点击按钮和选择选项，你正在打字的窗口可以留在前台。它是 agent-desktop 和 agent-browser 的独立 Windows 构建，采用 Apache-2.0 许可证。</p>

<p lang="en">The Slipwing README describes a Windows automation task where an agent looks up information in Chrome and enters it in a desktop app in the same script. The maintainer says Slipwing can fill fields, click buttons, and select options in an inactive window while the window you’re typing in stays in front. It is an independent Windows build of agent-desktop and agent-browser under the Apache-2.0 license.</p>

<p lang="zh-CN">如果你经常在网页和桌面软件之间搬数据，可以先选一张不需要提交的测试表单，观察字段能否填对、前台焦点有没有被抢走。本文依据项目文档，未运行验证。对最小化窗口和模态弹窗，现有材料还无法确认同样的表现。<a href="https://github.com/narmi924/slipwing">Slipwing 项目仓库</a></p>

<p lang="en">If you regularly move data from a web page into a desktop app, start with a test form that needs no submission. Check whether the right fields fill in and whether your foreground window keeps focus. This account draws on the project documentation without hands-on testing. The available material leaves behavior with minimized windows and modal dialogs unverified. <a href="https://github.com/narmi924/slipwing">Slipwing project repository</a></p>
