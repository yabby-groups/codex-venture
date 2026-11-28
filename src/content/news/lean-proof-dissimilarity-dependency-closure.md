---
category: "coding"
summaryEn: "In a small Lean 4 and Mathlib comparison, dependency closure tracked judgments about differences between proofs most closely. It offers a first pass for deciding which generated proofs deserve a closer read."
summaryZh: "在一组小规模 Lean 4 和 Mathlib 比较中，依赖闭包最贴近对证明差异的直觉判断，可用于粗筛值得细读的生成证明。"
tags: ["lean", "mathlib", "formal-verification"]
titleEn: "Lemma dependencies can help decide which generated proofs to read first"
titleZh: "批量筛查生成证明时，可以先看它们依赖哪些引理"
editorial: {"score": 77, "tier": "standard", "audience": "adjacent"}
published: "2026-11-29T04:02:12+08:00"
sources: [{"title": "How Far Apart Are Two Proofs? Measuring Proof Dissimilarity in a Proof Kernel and in Lean/Mathlib", "url": "https://arxiv.org/abs/2611.31811"}]
---
<p lang="zh-CN">Furstenberg 用拓扑方法证明素数有无限多个，但在一项经内核检查的比较中，这个证明构造出的见证与欧几里得证明完全相同。预印本《How Far Apart Are Two Proofs?》v1 的作者比较了五个素数无穷证明。原始语法难以区分改写和新论证，依赖和结构度量更符合这些案例中的直觉排序，部分语义度量则把顺序反了过来。</p>

<p lang="en">Furstenberg uses topology to prove that there are infinitely many primes, yet in one kernel-checked comparison his proof produced exactly the same witness as Euclid’s. In v1 of the <em>How Far Apart Are Two Proofs?</em> preprint, the authors compared five proofs of the infinitude of primes. Raw syntax struggled to distinguish rewrites from different arguments. Dependency and structure measures followed the intuitive ordering in those cases more closely, while some semantic measures reversed it.</p>

<p lang="zh-CN">作者又用 Lean 4 和 Mathlib 中三个定理的 19 个证明作比较，依赖闭包度量最贴近这组案例的直觉判断。处理成批的模型生成证明时，可以按证明直接和间接依赖的引理先做一轮粗筛，再人工查看代表性证明。研究的规模支持把依赖差异用作阅读排序的线索，论证是否有新意仍需阅读证明本身。</p>

<p lang="en">The authors repeated the comparison in Lean 4 and Mathlib using 19 proofs of three theorems. Dependency-closure measures tracked intuitive judgments most closely in that sample. For a batch of model-generated proofs, the lemmas each proof depends on directly and indirectly can help prioritize which examples to read. The study supports using those differences as a screening signal, with novelty still judged by reading the arguments.</p>
