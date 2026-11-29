---
category: "models"
summaryEn: "In a state-tracking benchmark, accuracy fell to about 10% with full conversation history while logical coherence changed far less. A verified state summary scored substantially higher."
summaryZh: "在一项多轮状态跟踪实验里，保留完整对话历史时，准确率跌至约一成，逻辑连贯性的变化却小得多。经核验的状态摘要显著提高了得分。"
tags: ["llm", "state-tracking", "evaluation"]
titleEn: "An assistant can sound coherent after losing track of the task"
titleZh: "对话还很连贯，模型却已跟丢任务状态"
blocks: [{"kind": "notice", "text": {"en": "Pick a few turns with objectively checkable answers. Compare the full transcript with a verified task-state snapshot while keeping the model and task fixed. Score the answers directly across multiple conversations.", "zh": "挑几个能客观判分的轮次。在模型和任务相同的条件下，对比完整对话记录与已核验的任务状态快照。跨多条会话直接核对答案。"}, "title": {"en": "Check whether your workflow drifts", "zh": "检查自己的工作流有没有跑偏"}}]
editorial: {"score": 89, "tier": "featured", "audience": "core"}
published: "2026-11-29T15:45:31+08:00"
sources: [{"title": "The Silent Cost of Conversation History in LLM Reasoning", "url": "https://arxiv.org/abs/2611.20071"}]
---
<p lang="zh-CN">在论文作者设计的 CDR-Stream 状态跟踪任务中，保留完整对话历史时，模型准确率在难度匹配的条件下约 20 轮内从六成降到一成。改用经求解器验证的状态摘要，准确率比完整历史条件高出 52 至 59 个百分点。每轮都有可精确核对的答案。<a href="https://arxiv.org/abs/2611.20071">论文摘要</a></p>

<p lang="en">In CDR-Stream, a state-tracking task designed by the paper’s authors, accuracy with the full conversation history fell from about 60% to 10% within roughly 20 turns at matched difficulty. A solver-verified state summary yielded accuracy 52 to 59 percentage points higher than the full-history condition. Each turn had an exact answer. <a href="https://arxiv.org/abs/2611.20071">Paper abstract</a></p>

<p lang="zh-CN">逻辑连贯性和一致性的降幅远小于准确率，稳定性指标反而上升。作者测试的监测方法没有给出跨模型都可靠的预警，且第二项研究中依赖重复测量的指标只有 GPT-4o-mini 的数据完整。维护长会话助手时，可以把已完成步骤、当前约束和待处理项保存在可独立核对的状态记录里，再用可判分的检查点衡量助手是否跟得上。</p>

<p lang="en">Logical coherence and consistency declined far less than accuracy, and the stability metric rose. The monitors tested yielded no reliable early warning across models. In the second study, metrics that relied on repeated measurements were complete only for GPT-4o-mini. If you maintain a long-running assistant, keep completed steps, current constraints, and pending items in a task record you can verify independently, then use scorable checkpoints to see whether the assistant is keeping up.</p>
