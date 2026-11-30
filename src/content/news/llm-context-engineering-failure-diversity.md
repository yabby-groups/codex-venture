---
category: "models"
summaryEn: "On reasoning benchmarks, automated instruction writing yielded smaller gains as failures grew more varied. Scaling the model or adding generation rounds brought no consistent improvement."
summaryZh: "在推理基准上，失败模式越多样，从中自动提炼指令的收益往往越小。换更大的模型或增加生成轮次也未带来稳定改善。"
tags: ["context-engineering", "reasoning", "evaluation"]
titleEn: "AI-written rules helped less when the failures had less in common"
titleZh: "失败越不相似，模型从日志里提炼规则的收益往往越小"
editorial: {"score": 86, "tier": "featured", "audience": "core"}
published: "2026-11-30T12:46:20+08:00"
sources: [{"title": "Revisiting LLMs as Context Engineers", "url": "https://arxiv.org/abs/2611.30494"}]
---
<p lang="zh-CN">让模型从失败日志里提炼通用指令，收益可能取决于这些失败有多相似。Junrui Zhang 等人比较了多种自动上下文构建方法，覆盖不同推理任务和多个约 80 亿参数的模型系列。没有一种方法在所有任务上都胜出，思维链提示也是对照之一。模型做得更大，或增加生成轮次，同样未带来稳定增益。<a href="https://arxiv.org/abs/2611.30494">arXiv 预印本</a></p>

<p lang="en">How much a model gains from turning failure logs into reusable instructions may depend on how similar those failures are. Junrui Zhang and colleagues compared several automated context engineering methods across reasoning tasks and multiple model families at the 8B scale. No method won on every task, and chain-of-thought prompting was among the baselines. Larger models and more generation rounds also failed to yield consistent gains. <a href="https://arxiv.org/abs/2611.30494">arXiv preprint</a></p>

<p lang="zh-CN">在论文的模型和数据集上，失败模式越多样，性能增益往往越小，相关系数为 −0.5。维护 AGENTS.md 或项目提示词时，可以把这个结果当成一个待验证的思路：先按原因归组，从反复出现的一类失败中提炼一条规则，再用没参与归纳的样例和原版指令做对照。论文报告的是推理基准上的相关性。</p>

<p lang="en">Across the models and datasets in the paper, more diverse failure modes tended to come with smaller gains, with a correlation of −0.5. For an AGENTS.md file or project prompt, that suggests an experiment: group failures by cause, write a rule for one recurring pattern, and compare it with the original instructions on examples held out from rule writing. The reported correlation comes from reasoning benchmarks.</p>
