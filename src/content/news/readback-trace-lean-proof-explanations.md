---
category: "open-source"
summaryEn: "Readback 0.10.1 ties individual sentences in a mathematical explanation to Lean source lines. A small Lean 4 project offers a place to see how the mapping works."
summaryZh: "Readback 0.10.1 把数学讲解逐句对应到 Lean 源码行。仓库附有一个小型 Lean 4 项目和示例输出，可以对照阅读。"
tags: ["readback", "lean-4", "formal-mathematics"]
titleEn: "Readback traces proof explanations back to Lean source lines"
titleZh: "Readback 让证明讲解逐句回查 Lean 源码"
type: "open-source"
version: "0.10.1"
verified: "2026-11-30"
status: "current"
tested: false
project: "b1b877ccf390c7315415a677c16bca1fc1934e00f444f95c9f9568fc6ae7ff2b"
editorial: {"score": 73, "tier": "standard", "audience": "vertical"}
published: "2026-11-30T09:46:19+08:00"
sources: [{"title": "nasqret/readback", "url": "https://github.com/nasqret/readback"}]
---
<p lang="zh-CN">要核对一段「前 n 个奇数之和等于 n²」的证明讲解，可以从其中一句回查它对应的 Lean 源码。Bartosz Naskręcki 的 Readback 将编译过的 Lean 开发项目转写成可读的数学讲解。按项目 README 的说明，讲解逐句关联所描述的源码行，再由程序检查这些关联。</p>

<p lang="en">When reading an explanation of why the first n odd numbers sum to n², you can trace an individual sentence back to the Lean source it describes. Bartosz Naskręcki’s Readback renders compiled Lean developments as readable mathematics. According to the README, each sentence is tied to the source lines it describes, and a program checks those links.</p>

<p lang="zh-CN">仓库的 <code>examples/tiny-lean</code> 是一个无依赖的 Lean 4 项目，共 104 行，包含奇数求和与高斯求和。<code>examples/tiny-sample</code> 收录了其中一个单元的输出，可以把它和源码并排阅读，看看讲解里的哪一句对应哪几行。Readback 0.10.1 仍是早期版本，本文依据文档与仓库列出的示例，未运行检查程序。<a href="https://github.com/nasqret/readback">项目与示例</a></p>

<p lang="en">The repository’s <code>examples/tiny-lean</code> is a dependency-free, 104-line Lean 4 project covering the sum of odd numbers and Gauss’s sum. The <code>examples/tiny-sample</code> directory contains output for one unit. Read it alongside the source to see which lines an explanation sentence refers to. Readback 0.10.1 is an early release. This account draws on the documentation and the examples listed in the repository, and we did not run the checker. <a href="https://github.com/nasqret/readback">Project and examples</a></p>
