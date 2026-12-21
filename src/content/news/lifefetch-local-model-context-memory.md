---
category: "coding"
summaryEn: "Lifefetch illustrates how a longer context can push a local model beyond GPU memory, while making clear that its figures are estimates rather than speed tests."
summaryZh: "Lifefetch 用内存估算展示上下文变长如何让本地模型超出显存；数字并非推理速度实测。"
tags: ["local-models", "hardware", "linux", "macos"]
titleEn: "Lifefetch shows how context length changes local-model memory needs"
titleZh: "上下文变长后，本地模型还放得进显存吗？Lifefetch 给出估算"
type: "insights"
version: "README verified 2026-12-21"
verified: "2026-12-21"
status: "current"
tested: false
editorial: {"score": 76, "tier": "standard", "audience": "core"}
published: "2026-12-21T16:07:17+08:00"
sources: [{"title": "Show HN: Lifefetch, a Rust fetch CLI for hardware era and local LLM fit", "url": "https://github.com/bhanuprassad/lifefetch"}]
---
<p lang="zh-CN">同一个本地模型，能否放进显存可能随上下文长度改变。Bhanu Pilleti 的 <a href="https://github.com/bhanuprassad/lifefetch">Lifefetch</a> 是一个适用于 Linux 和 macOS 的 Rust 命令行工具，可以展示硬件信息并估算本地模型的内存需求。项目给出的例子里，Qwen 2.5 32B Q4_K_M 在 8k 上下文下约需 22.7 GiB，换成 32k 后约需 28.7 GiB；在 24 GiB RTX 3090 上，后者会让一部分模型进入系统内存。</p>

<p lang="en">Whether a local model fits in GPU memory can change with its context length. Bhanu Pilleti’s <a href="https://github.com/bhanuprassad/lifefetch">Lifefetch</a> is a Rust command-line tool for Linux and macOS that displays hardware information and estimates local-model memory needs. Its example puts Qwen 2.5 32B Q4_K_M at roughly 22.7 GiB with an 8k context and 28.7 GiB with 32k; on a 24 GiB RTX 3090, the latter would place part of the model in system RAM.</p>

<p lang="zh-CN">项目提供 <code>lifefetch --caps</code> 查看模型适配估算，也可以用 <code>lifefetch --caps --context 32k</code> 比较更长的上下文。作者明确说明这些数字是内存估算，不是推理速度实测；具体估算方法和覆盖范围在所给资料中不足以核实。以上为资料研究，编辑部未运行工具。</p>

<p lang="en">The project offers <code>lifefetch --caps</code> for model-fit estimates and <code>lifefetch --caps --context 32k</code> to compare a longer context. The author describes the figures as memory estimates, not measured inference speeds; the supplied material does not establish the full estimation method or coverage. This is a documentation-based account, and we did not run the tool.</p>
