---
category: "open-source"
summaryEn: "Sway puts five coding CLIs in one Windows app. Its maintainer describes automatic model switching at rate limits, while the docs leave the contents of a handoff unspecified."
summaryZh: "Sway 把五种编码 CLI 放进同一个 Windows 应用。维护者介绍了限流后的自动换模型设计，文档暂未说明交接时会带上哪些上下文。"
tags: ["windows", "coding-agents", "rate-limits"]
titleEn: "Sway brings five coding CLIs to Windows and plans for rate limits"
titleZh: "Sway 把五种编码 CLI 放进 Windows 桌面，遇限流可切换模型"
type: "open-source"
version: "Windows 10/11 documentation reviewed 2026-12-08"
verified: "2026-12-09"
status: "current"
tested: false
project: "984288fd687536beb5ab0fbf1f458b8fd31e01946baa2d8dc043b97440f8fa90"
editorial: {"score": 68, "tier": "standard", "audience": "core"}
published: "2026-12-09T08:11:49+08:00"
sources: [{"title": "k4riot/sway", "url": "https://github.com/k4riot/sway"}]
---
<p lang="zh-CN">12 月 8 日收录的 Sway 把 pi、Claude Code、Codex、OpenCode 和 Gemini CLI 放进同一个 Windows 桌面应用。按维护者 k4riot 的描述，当免费模型触发限流时，Sway 会切到下一个免费模型继续当前对话。对话拉长后，它也会压缩较早的内容。</p>

<p lang="en">Sway, recorded on December 8, 2026, brings pi, Claude Code, Codex, OpenCode, and Gemini CLI into one Windows desktop app. Maintainer k4riot describes a fallback that switches to the next free model when a free model hits a rate limit. Sway also condenses older portions of long conversations.</p>

<p lang="zh-CN">如果你想让后继模型接着改代码，值得核对它是否还拿得到任务约束和此前的工具结果。项目文档介绍了切换与压缩，但现有资料没有交代切换时具体传递哪些内容。本文未运行限流切换测试。</p>

<p lang="en">If you want the next model to pick up a code change, check whether it still has the task constraints and prior tool results. The documentation describes switching and compression but leaves open what gets passed along in a switch. Codex Venture did not run a rate-limit handoff test.</p>

<p lang="zh-CN">项目标注支持 Windows 10 和 11，采用 MIT 许可证。README 介绍的是按用户安装的 x64 安装包，无需管理员权限，并注明安装包未签名时可能触发 SmartScreen 提示。<a href="https://github.com/k4riot/sway">项目仓库</a></p>

<p lang="en">The project lists Windows 10 and 11 and uses the MIT license. The README describes a per-user x64 installer that needs no administrator rights and notes that an unsigned installer may trigger a SmartScreen warning. <a href="https://github.com/k4riot/sway">Project repository</a></p>
