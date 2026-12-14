---
category: "coding"
summaryEn: "A Clojure code-generation project uses validated JSON syntax fragments and deterministic assembly to divide work for a small local model."
summaryZh: "一个 Clojure 代码生成项目用可校验的 JSON 语法片段和确定性组装，为小型本地模型拆分任务。"
tags: ["local-models", "code-generation", "clojure"]
titleEn: "A code-generation harness asks a local model for JSON fragments"
titleZh: "让本地模型先写 JSON 片段，再拼装成 Clojure 代码"
type: "insights"
version: "README verified 2026-12-14"
verified: "2026-12-15"
status: "current"
tested: false
editorial: {"score": 69, "tier": "standard", "audience": "core"}
published: "2026-12-15T00:02:55+08:00"
sources: [{"title": "Show HN: Local LLM code-generation with Gemma 4 e2B via JSON AST to Clojure", "url": "https://github.com/quadracollision/llmisp"}]
---
<p lang="zh-CN">让小型本地模型一次写出完整程序并非唯一选择。JSON AST Agent Harness 的项目说明提出另一种流程：先让模型输出受约束的 JSON 抽象语法树片段，也就是用结构化数据表示代码，再由程序校验、拼装并转换为 Clojure。</p>

<p lang="en">A small local model does not have to produce an entire program in one pass. The JSON AST Agent Harness README describes another approach: the model emits constrained fragments of a JSON abstract syntax tree, a structured representation of code, which the harness validates, assembles and lowers into Clojure.</p>

<p lang="zh-CN">按照项目说明，流程先从文字需求生成经过清理的约定，再建立确定性的程序骨架，把查询过滤、派生列和界面组件等细节拆成小步骤生成。校验涵盖结构、字段来源和类型流，生成与修复过程则记录在 SQLite 中。<a href="https://github.com/quadracollision/llmisp">项目页面</a>称，已验证的本地配置是通过 llama.cpp 服务的 Gemma 4 E2B GGUF；其他模型尚未测试。这是一项资料发现，本站未运行该项目，也无法据此判断生成代码的质量。</p>

<p lang="en">According to the project, a planner first derives a sanitized contract from the text specification, then builds a deterministic skeleton and generates details such as query filters, derived columns and GUI components in smaller steps. Checks cover structure, field provenance and type flow, while generation and repair artifacts are recorded in SQLite. The <a href="https://github.com/quadracollision/llmisp">project page</a> identifies Gemma 4 E2B GGUF served through llama.cpp as its validated local setup; other models remain untested. This is a documentation-based discovery: we have not run the project and cannot assess the quality of its generated code from the supplied material.</p>
