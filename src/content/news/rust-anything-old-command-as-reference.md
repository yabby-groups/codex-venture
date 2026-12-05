---
category: "coding"
summaryEn: "Rust Anything starts a coding agent on one slow command. Keep the original executable so you can compare behavior on representative inputs before measuring speed."
summaryZh: "Rust Anything 让编码 Agent 从一条慢命令开始移植。保留旧版，用代表性输入核对行为，通过后再测速。"
tags: ["rust", "coding-agents", "testing"]
titleEn: "Port one slow command to Rust and keep the original as a reference"
titleZh: "先移植一条慢命令，用旧版验收 Rust 改写"
type: "insights"
version: "Project README reviewed 2026-12-05"
verified: "2026-12-06"
status: "current"
tested: false
editorial: {"score": 72, "tier": "standard", "audience": "core"}
published: "2026-12-06T00:02:11+08:00"
sources: [{"title": "Port your codebase to Rust with AI coding agents", "url": "https://github.com/erkamyaman/rust-anything"}]
---
<p lang="zh-CN">先挑一条跑得慢、又容易准备代表性输入的命令，把它留作 Rust 移植的验收基准。Erkam Yaman 的 <em>Rust Anything</em> 就从一条慢命令切入。项目 README 展示了怎样让编码 Agent 从这条命令开始移植，再用项目的验收检查判断该轮改写是否过关。<a href="https://github.com/erkamyaman/rust-anything">官方仓库</a></p>

<p lang="en">Pick one slow command for which you can prepare representative inputs, and keep the original as a reference for the Rust port. That is the starting point for Erkam Yaman’s <em>Rust Anything</em>. The README shows a coding agent starting with that command and checking the resulting port against the project’s acceptance gate. <a href="https://github.com/erkamyaman/rust-anything">Official repository</a></p>

<p lang="zh-CN">选用例时，把调用者依赖的行为写进验收条件。正常输入可以核对输出，错误输入可以核对退出状态。如果有下游脚本读取输出，就把它依赖的格式也纳入检查。新版在这些用例上通过后，再用同一批输入比较耗时。</p>

<p lang="en">Choose cases around the behavior callers rely on. Compare output for valid inputs and exit status for invalid ones. If a downstream script reads the output, check the format that script expects. Once the new command passes those cases, time both versions on the same inputs.</p>

<p lang="zh-CN">README 指向项目方的移植记录，并称其中列有日期、命令和中途失败的用例。本文依据项目文档，未运行工具或复核这些记录中的结果。一次验收能说明什么，取决于实际跑了哪些用例。</p>

<p lang="en">The README points to the project’s own porting logs, which it says include dates, commands, and cases that failed along the way. This account is based on the documentation. We did not run the tool or verify those results. A passing gate covers the cases it actually ran.</p>
