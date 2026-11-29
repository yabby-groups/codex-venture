---
category: "coding"
summaryEn: "A circuit converter passed all 640 tasks in a Qiskit-to-CUDA-Q preprint. For teams that need maintainable source, results on unfamiliar coding styles show why the choice between prompting and fine-tuning depends on the model."
summaryZh: "一项 Qiskit 迁移预印本报告，电路转换器通过了全部 640 道测试。若还要交付可维护的源码，未见编码风格上的结果显示，提示和微调的取舍取决于所用模型。"
tags: ["qiskit", "cuda-q", "lora", "quantum-computing"]
titleEn: "A Qiskit-to-CUDA-Q converter passed all 640 tasks in a circuit benchmark"
titleZh: "Qiskit 迁移到 CUDA-Q，一种电路转换器通过了全部 640 题"
editorial: {"score": 78, "tier": "standard", "audience": "vertical"}
published: "2026-11-30T03:46:17+08:00"
sources: [{"title": "When Does Fine-Tuning Beat Prompting for Qiskit-to-CUDA-Q Translation? An Execution-Verified Study", "url": "https://arxiv.org/abs/2611.29793"}]
---
<p lang="zh-CN">在 Ana Paula Appel 于 2026 年 11 月 22 日提交的预印本中，一个先运行 Qiskit 代码构造电路、再映射到 CUDA-Q 的转换器，通过了全部 640 道测试题。如果迁移交付物只要求复现电路行为，可以先在自己的电路上评估这条路线。论文通过比较生成电路与 Qiskit 参考电路的态向量来验收，保真度门槛为 0.999。在该评测中，仅比较测量计数漏掉了全部只涉及相位的错误。</p>

<p lang="en">In a preprint submitted on November 22, 2026, Ana Paula Appel reports that a converter passed all 640 test tasks by running the Qiskit code to construct each circuit and then mapping it to CUDA-Q. If reproducing circuit behavior is the deliverable, that approach is worth evaluating on your own circuits first. The study compared the generated and reference state vectors using a fidelity threshold of 0.999. Comparing measurement counts alone missed every phase-only error in the evaluation.</p>

<p lang="zh-CN">如果团队还要交付便于维护的 CUDA-Q 源码，可以把训练中未见的编码风格留作单独测试。论文中，Nemotron 3 Nano 4B 用 LoRA 微调后总体得分为 83.9%，与四样本提示的 83.1% 接近，但在未见风格上只有 48.5%，低于提示的 65.5%。Qwen2.5-Coder 7B 则在总体和未见风格两项上都从 LoRA 获益。作者还在三款受测模型上都观察到了微调后的 Qiskit 回归，继续依赖模型处理 Qiskit 的团队也应保留这项测试。</p>

<p lang="en">If the team also needs maintainable CUDA-Q source, set aside an unfamiliar coding style as a separate test. On Nemotron 3 Nano 4B, LoRA scored 83.9% overall, close to 83.1% with a four-shot prompt. On the unseen style, LoRA scored 48.5% against the prompt’s 65.5%. Qwen2.5-Coder 7B improved with LoRA both overall and on the unseen style. Appel also observed a drop in Qiskit performance after fine-tuning across all three models tested, so teams that still rely on the model for Qiskit work have a reason to keep that regression check.</p>
