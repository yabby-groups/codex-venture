---
category: "coding"
summaryEn: "Qwen Code’s live preview can send a selected element or console diagnostics into the coding conversation, with an opt-in local proxy for development servers."
summaryZh: "Qwen Code 的网页预览可将点选的元素或控制台诊断送进编程对话；功能针对本机开发服务器，开启后使用临时本地代理。"
tags: ["qwen-code", "web-preview", "debugging"]
titleEn: "Qwen Code lets developers point to a page element in chat"
titleZh: "Qwen Code 网页预览支持点选元素，直接交给编程助手"
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2026-12-21T12:00:58+08:00"
sources: [{"title": "Release v0.30.9", "url": "https://github.com/QwenLM/qwen-code/releases/tag/v0.30.9"}]
---
<p lang="zh-CN">在 Qwen Code 的网页预览中，开发者现在可以点选出问题的元素，把它的 CSS 选择器、位置和尺寸，以及经过清理的 HTML 片段放进当前对话的输入框。处理运行时问题时，也可以从诊断抽屉一键把控制台警告和错误发给助手；抽屉最多保留 50 条记录。</p>

<p lang="en">In Qwen Code’s live web preview, developers can now click a problem element to put its CSS selector, position and dimensions, and a sanitized HTML snippet into the current conversation’s composer. For runtime problems, a diagnostics drawer can send console warnings and errors to the assistant in one click; it retains up to 50 entries.</p>

<p lang="zh-CN">该功能已进入 v0.30.9，适用于 <code>qwen serve</code> Web Shell 和 Qwen Code Desktop 中的本机开发服务器。Inspect 和 Console diagnostics 都需要主动开启：开启后，工具会启动临时本地代理，并向页面注入桥接脚本；两者均未开启时，预览仍直接使用 iframe。点选时按住 Shift 可以继续选择，按 Escape 则取消。</p>

<p lang="en">Included in v0.30.9, the feature works with local development servers in both the <code>qwen serve</code> Web Shell and Qwen Code Desktop. Inspect and Console diagnostics are opt-in: enabling either starts a temporary local proxy and injects a bridge script into the page. With both off, the preview continues to use the iframe directly. Hold Shift to keep selecting elements, or press Escape to cancel.</p>
