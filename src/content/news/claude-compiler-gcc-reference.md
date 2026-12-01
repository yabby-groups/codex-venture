---
titleZh: 16 个 Claude Agent 卡在同一个缺陷后，研究员怎样拆解内核构建
titleEn: How a researcher got 16 Claude agents past the same kernel build bug
summaryZh: Nicholas Carlini 让 GCC 编译大部分内核文件，把一次让智能体反复撞上同一故障的构建，拆成可并行排查的编译器缺陷。
summaryEn: Nicholas Carlini used GCC to compile most of the kernel so the agents
  could isolate different bugs in the C compiler they were building.
type: stories
category: agents
published: "2026-11-25T20:55:05+08:00"
verified: "2026-11-25"
version: Anthropic account, 2026-02-05
status: current
tested: false
tags:
  - ai-stories
sources:
  - title: Nicholas Carlini / Anthropic engineering account
    url: https://www.anthropic.com/engineering/building-c-compiler
updated: "2026-12-01"
---
<p lang="zh-CN">16 个 Claude 智能体开始构建 Linux 内核后，反复撞上同一个编译缺陷，还会覆盖彼此的修复。在 Anthropic 研究员 Nicholas Carlini 的实验里，这些智能体原本能在同一个代码库里各挑一项失败的测试，分头修复用 Rust 从零写出的 C 编译器。到了整套内核构建，大家却都被同一个故障挡住了。</p>

<p lang="en">When 16 Claude agents tried to build the Linux kernel, they kept hitting the same compiler bug and overwriting one another’s fixes. In Anthropic researcher Nicholas Carlini’s experiment, the agents had been able to pick separate failing tests while working on a C compiler written from scratch in Rust. The kernel build stopped them all at the same failure.</p>

<p lang="zh-CN">Carlini 改了测试程序，让 GCC 编译大部分内核源文件，把随机选出的一小部分交给新编译器。混合构建失败时，就把其中一些文件交回 GCC，再看故障是否仍然出现。这样逐步缩小排查范围，智能体就能分头处理不同文件触发的缺陷。还有一类问题需要额外排查：有些文件单独交给新编译器都能通过，两个一起交给它时，构建却会失败。</p>

<p lang="en">Carlini changed the test harness so GCC compiled most of the kernel and the new compiler handled a randomly selected subset of source files. When the mixed build failed, he could switch some of those files back to GCC and check whether the failure persisted. Narrowing the search this way gave the agents different bugs to work on. Some failures still took a separate round of debugging because they appeared only when the new compiler handled two particular files together.</p>

<p lang="zh-CN">Carlini 在 2026 年 2 月 5 日发表的记录中说，整个 Opus 4.6 实验历时约两周，跑了近 2,000 次 Claude Code 会话，API 费用接近 2 万美元。据他报告，产出的编译器能在 x86、ARM 和 RISC-V 上构建可启动的 Linux 6.9。x86 的 16 位启动代码仍由 GCC 编译，演示也使用了 GCC 工具链的汇编器和链接器。本文依据 Carlini 的自述，本站未复跑该实验。</p>

<p lang="en">In his February 5, 2026 account, Carlini said the full Opus 4.6 experiment took about two weeks, ran for nearly 2,000 Claude Code sessions, and cost just under $20,000 in API fees. He reported bootable Linux 6.9 builds for x86, ARM, and RISC-V. GCC still compiled the 16-bit x86 boot code, and the demo used the GCC toolchain’s assembler and linker. Codex Venture did not rerun the experiment.</p>
