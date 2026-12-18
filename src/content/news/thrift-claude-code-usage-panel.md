---
category: "coding"
summaryEn: "An unofficial plugin puts Claude Code usage and chat size above the input box, with clear limits on what its savings estimate covers."
summaryZh: "一个非官方插件把 Claude Code 额度和会话大小放到输入框上方，但其节省数字只覆盖被省略的文本。"
tags: ["claude-code", "plugins", "usage"]
titleEn: "Thrift puts Claude Code usage above the input box"
titleZh: "Thrift 把 Claude Code 额度显示在输入框上方"
editorial: {"score": 68, "tier": "standard", "audience": "core"}
published: "2026-12-18T22:00:42+08:00"
sources: [{"title": "Reanexx/thrift", "url": "https://github.com/Reanexx/thrift"}]
---
<p lang="zh-CN">Claude Code 会话接近额度上限时，Thrift 想让消耗更容易看懂：<a href="https://github.com/Reanexx/thrift">项目 README</a> 称，这个非官方插件在输入框上方显示已用额度、每次对话的成本和会话大小，并尝试减少对话中的内容浪费。本文依据项目 README，编辑部未自行运行测试。</p>

<p lang="en">When a Claude Code session approaches its usage limit, Thrift aims to make the consumption easier to understand. Its <a href="https://github.com/Reanexx/thrift">README</a> says the unofficial plugin displays limit usage, per-chat cost and conversation size above the message box, while trying to reduce unnecessary content in chats. This article is based on the project README; we have not run the plugin ourselves.</p>

<p lang="zh-CN">项目作者说明，显示的「节省」只是估算，只计算被省略的文本；短回复不会计入，而且只有很长的输出被缩短后数字才会变化。插件不会缩短 Claude 请求的文件和搜索结果，也无法压缩已经截取的截图。它需要支持插件面板的 Claude Code；作者称已在 Windows 的 2.1.347 版本上构建和测试，尚未测试 macOS 或 Linux。</p>

<p lang="en">The author says the displayed savings are estimates that count only omitted text, not shorter replies, and change only after a very long output is shortened. Thrift does not shorten files or search results requested by Claude, and cannot compress screenshots already taken. It requires a Claude Code version that supports plugin panels; the author reports building and testing it on Windows with version 2.1.347, but has not tried macOS or Linux.</p>
