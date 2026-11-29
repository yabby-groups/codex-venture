---
category: "models"
summaryEn: "A preprint reports that short teacher continuations beat the strongest behavior-cloning baseline tested on two benchmarks at lower estimated inference cost. Its accounting includes teacher outputs that never make it into training."
summaryZh: "预印本报告显示，在两项基准上，从学生轨迹接着示范几步，准确率超过最强的受测行为克隆基线，估算推理成本也更低。成本统计计入了最终未用于训练的教师输出。"
tags: ["agents", "fine-tuning", "training-data"]
titleEn: "A few teacher steps cut data-collection costs in agent fine-tuning experiments"
titleZh: "Agent 微调实验中，教师接着示范几步就能降低采数成本"
editorial: {"score": 74, "tier": "standard", "audience": "vertical"}
published: "2026-11-29T12:05:13+08:00"
sources: [{"title": "A Few Teacher Steps Go a Long Way: Efficient SFT Data Collection for LLM Agents", "url": "https://arxiv.org/abs/2607.04574"}]
---
<p lang="zh-CN">Junze Ye 等人在 11 月 24 日修订的 arXiv 预印本 v3 中比较了两种采集 Agent 微调数据的方式：追加从头到尾的教师示范，或让教师模型从学生已经走出的轨迹接着做几步。在 HotpotQA 和 OpenThoughts-TB-Dev 上，短续写的准确率超过实验中最强的行为克隆基线，估算的教师推理成本分别低 20% 和 83%。在 ALFWorld 上，五步续写比续写到终点少用 22% 的教师 token，准确率仅小幅下降。<a href="https://arxiv.org/abs/2607.04574">论文原文</a></p>

<p lang="en">In the third version of their arXiv preprint, revised November 24, Junze Ye and colleagues compare two ways to collect agent fine-tuning data: adding full teacher demonstrations or asking the teacher model to take a few steps from a point the student has already reached. On HotpotQA and OpenThoughts-TB-Dev, short continuations beat the strongest behavior-cloning baseline tested at estimated teacher-inference costs that were 20% and 83% lower, respectively. On ALFWorld, five-step continuations used 22% fewer teacher tokens than continuations run to completion, with a small accuracy loss. <a href="https://arxiv.org/abs/2607.04574">Original paper</a></p>

<p lang="zh-CN">论文把教师推理开销和最终保留的训练 token 分开统计。若流程让教师跑到终点、只保留成功轨迹，随后丢掉的输出也消耗了推理预算。评估下一轮采数时，可以用同一批学生轨迹比较短续写与完整续写，把所有教师输出都计入开销，再结合下游任务的成功率选择续写长度。</p>

<p lang="en">The paper tracks teacher-inference cost separately from the training tokens ultimately retained. When the teacher runs to completion and only successful traces are kept, discarded outputs still consume inference budget. To compare short and full continuations in the next collection round, use the same student rollouts, count all teacher output toward cost, and choose a continuation length based on downstream task success.</p>
