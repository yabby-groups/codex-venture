---
category: "coding"
summaryEn: "A missing dataset attachment sent zeroed instructions into a code-editing model. Check a real batch and a few held-out edits before spending hours on a run."
summaryZh: "训练脚本读入了任务向量，模型却始终收到全零指令。用正式入口抓一批数据，再用留出样本检查完整编辑，可以在长跑前发现这个接线错误。"
tags: ["training", "debugging", "evaluation"]
titleEn: "Check whether task instructions reach your training model"
titleZh: "开跑前，确认任务指令真的送到了模型"
blocks: [{"kind": "notice", "text": {"en": "This startup check is adapted from Hrijul Dey’s published postmortem. The reported metrics describe that training run.", "zh": "这套开跑检查改编自 Hrijul Dey 的公开复盘。文中的指标来自作者报告的那次训练。"}, "title": {"en": "Source and scope", "zh": "资料来源与适用范围"}}]
type: "workflows"
version: "December 4, 2026 postmortem and adapted startup workflow"
verified: "2026-12-05"
status: "current"
tested: false
editorial: {"score": 84, "tier": "standard", "audience": "core"}
published: "2026-12-05T20:02:16+08:00"
sources: [{"title": "0% on every metric while the training curves said healthy", "url": "https://dev.to/hr1juldey/0-on-every-metric-while-the-training-curves-said-healthy-4le0"}]
---
<p lang="zh-CN">长跑启动前，先用正式训练入口取一批数据，在模型接收输入的位置查看指令张量。Hrijul Dey 报告，他的代码编辑模型训练损失从 4.4 降到 1.5，批次准确率达到 96%，完整编辑评估却是 0%。任务向量已经从缓存读进内存，训练脚本漏了把它绑定到数据集的一行代码，模型每批收到的指令都是全零。</p>

<p lang="en">Before committing to a long run, pull a batch through the real training entry point and inspect the instruction tensor where the model receives it. Hrijul Dey reports that his code-editing model’s training loss fell from 4.4 to 1.5 and batch accuracy reached 96%, while exact edits scored 0%. The training script loaded the task vectors into memory but missed the line that attached them to the dataset. Every batch reached the model with an all-zero instruction tensor.</p>

<p lang="zh-CN">Dey 的小规模过拟合脚本做了这一步绑定，所以它能通过检查。作者随后把绑定收拢到同一个函数里，遇到过期缓存或全零向量池就中止启动。把这套检查用到自己的训练时，先挑几条已知应有不同任务向量的样本，用样本 ID 核对进入模型的向量是否与源记录对应。这样连「张量有值，但配错了行」也能查出来。</p>

<p lang="en">Dey’s small overfitting script attached the vectors and passed its check. He then moved the attachment into a shared function that aborts startup on a stale cache or an all-zero pool. To adapt the check, pick a few examples expected to carry different task vectors. Use their sample IDs to match the vectors at the model input against the source records. That also catches nonzero vectors attached to the wrong rows.</p>

<p lang="zh-CN">正式长跑前，可以先用同一入口短跑，再拿几条留出的样本让模型只看待编辑内容和指令，自由生成完整编辑。保留逐条的预期结果和实际输出。若训练指标在涨，生成却持续漏掉指令要求，先查这些样本到达模型时带了什么，再决定是否加长训练。<a href="https://dev.to/hr1juldey/0-on-every-metric-while-the-training-curves-said-healthy-4le0">Hrijul Dey 的训练复盘</a></p>

<p lang="en">Run a short job through that same entry point before scaling up. Then give the model a few held-out examples with the content and instructions alone, and ask it to generate each complete edit. Keep the expected and generated edits side by side. If training metrics improve while generated edits keep missing the instruction, inspect what reached the model on those examples before extending the run. <a href="https://dev.to/hr1juldey/0-on-every-metric-while-the-training-curves-said-healthy-4le0">Hrijul Dey’s training postmortem</a></p>
