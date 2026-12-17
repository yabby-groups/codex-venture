---
category: "coding"
summaryEn: "A PostToolUse hook in Qwen Code v0.30.5 can redact or trim what the model receives, with defined behavior for malformed replacements and competing hooks."
summaryZh: "Qwen Code v0.30.5 的 PostToolUse Hook 可以遮盖或裁剪模型收到的工具输出，但不会撤销工具操作；格式错误和多个 Hook 也有明确处理规则。"
tags: ["qwen-code", "hooks", "coding-agents"]
titleEn: "Qwen Code hooks can rewrite tool output after the tool runs"
titleZh: "Qwen Code 可在工具执行后改写模型看到的输出"
editorial: {"score": 70, "tier": "standard", "audience": "core"}
published: "2026-12-17T14:00:03+08:00"
sources: [{"title": "Release v0.30.5", "url": "https://github.com/QwenLM/qwen-code/releases/tag/v0.30.5"}]
---
<p lang="zh-CN">Qwen Code v0.30.5 加入了一种控制工具输出的方式：PostToolUse Hook 可以通过 <code>hookSpecificOutput.updatedToolOutput.llmContent</code> 替换模型收到的内容，用来遮盖密钥或裁剪冗长结果。这个 Hook 在工具运行之后生效，工具已经产生的副作用不会撤销，<code>returnDisplay</code> 也保持不变。</p>

<p lang="en">Qwen Code v0.30.5 adds a way to control tool output: a PostToolUse hook can replace what the model receives through <code>hookSpecificOutput.updatedToolOutput.llmContent</code>, for example to redact a secret or trim a noisy result. The hook runs after the tool, so it cannot undo the tool’s effects; <code>returnDisplay</code> also remains unchanged.</p>

<p lang="zh-CN">合并该功能的 PR 说明，替换内容可以是字符串，也可以是由字符串、文本部分和内联数据部分组成的列表。如果提供了格式错误的替换，模型会收到工具已运行但输出被扣留的提示，而不会收到原始输出。并行 Hook 中，按配置顺序最后一个有效替换生效；但只要其中有无效替换，输出就会被扣留。顺序执行的 Hook 则会收到前一个 Hook 的替换结果。失败的命令 Hook 和异步 Hook 不能替换输出。</p>

<p lang="en">According to the merged PR, replacement content can be a string or a list of strings, text parts, and inline data parts. If a replacement is present but malformed, the model is told that the tool ran and its output was withheld; it does not receive the original. For parallel hooks, the last valid replacement in configuration order wins, but any invalid replacement causes the output to be withheld. Sequential hooks receive the preceding replacement. A failed command hook or an asynchronous hook cannot replace the output.</p>

<p lang="zh-CN">这项能力适合控制模型上下文，但不能把它当作所有界面的统一遮盖层。PR 指出，部分视图会使用发给模型的响应：例如读取短文本文件时，终端 Ctrl+O 详情和 ACP 内容会显示替换后的内容或扣留提示；与此同时，工具的 <code>returnDisplay</code> 不变。</p>

<p lang="en">The feature can control model context, but it should not be treated as a universal redaction layer across every interface. The PR notes that some views use the response sent to the model: for a short text-file read, terminal Ctrl+O details and ACP content show the replacement or the withholding message. The tool’s <code>returnDisplay</code> remains unchanged.</p>
