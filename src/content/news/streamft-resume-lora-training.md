---
category: "models"
summaryEn: "Use streamft 1.1.0 to save training state at regular intervals, resume from the last checkpoint, and verify that the step counter picks up where you expect."
summaryZh: "用 streamft 1.1.0 定期保存训练状态，重启后接上最近一次检查点，并核对训练步数。"
tags: ["streamft", "lora", "sft", "checkpoints"]
titleEn: "Resume an interrupted LoRA run from a streamft checkpoint"
titleZh: "LoRA 微调中断后，用 streamft 从检查点继续跑"
blocks: [{"code": "# Start training with periodic checkpoints.\nstreamft train --model-dir checkpoints/qwen0.5b_nf4 --sft --steps 2000 \\\n  --seq 512 --save checkpoints/run --save-every 50\n\n# Resume the same run after an interruption.\nstreamft train --model-dir checkpoints/qwen0.5b_nf4 --sft --steps 2000 \\\n  --seq 512 --resume checkpoints/run", "file": "", "kind": "code", "language": "shell", "title": {"en": "Save every 50 steps and resume toward step 2,000", "zh": "每 50 步保存一次，恢复后继续跑到第 2,000 步"}}]
type: "tutorials"
version: "1.1.0"
verified: "2026-12-03"
status: "current"
tested: false
editorial: {"score": 78, "tier": "standard", "audience": "core"}
published: "2026-12-03T04:01:20+08:00"
sources: [{"title": "streamft 1.1.0: resumable SFT checkpoints on a 6 GB GPU", "url": "https://dev.to/mycute_97b39c4e34027570f9/streamft-110-resumable-sft-checkpoints-on-a-6-gb-gpu-1beo"}]
---
<p lang="zh-CN">打算让 LoRA 微调跑一夜，先确认保存目录里会写入 <code>trainer_state.pt</code>。Atom Zero 的 streamft 1.1.0 发布说明写道，这份文件保存适配器权重、AdamW 优化器状态、当前步数、随机数状态和损失历史。旧文件如果只有 <code>adapter.pt</code>，仍可载入已有权重，但训练会从第 0 步开始。<a href="https://dev.to/mycute_97b39c4e34027570f9/streamft-110-resumable-sft-checkpoints-on-a-6-gb-gpu-1beo">Atom Zero 的发布说明</a></p>

<p lang="en">Before leaving a LoRA fine-tune running overnight, make sure the checkpoint directory will contain <code>trainer_state.pt</code>. Atom Zero’s streamft 1.1.0 release notes say that this file stores adapter weights, AdamW optimizer state, the current step, random-number state, and loss history. An older file containing only <code>adapter.pt</code> can initialize a run with existing weights, starting at step zero. <a href="https://dev.to/mycute_97b39c4e34027570f9/streamft-110-resumable-sft-checkpoints-on-a-6-gb-gpu-1beo">Atom Zero’s release notes</a></p>

<p lang="zh-CN">下面采用作者公开的命令示例，前提是已装好 streamft 1.1.0，且本地模型目录 <code>checkpoints/qwen0.5b_nf4</code> 已准备好。用 <code>--save</code> 指定检查点目录，<code>--save-every 50</code> 设定保存间隔。中断后用 <code>--resume</code> 指向同一目录，<code>--steps 2000</code> 仍表示整次训练的总目标。比如第 350 步已保存、任务在第 370 步中断，恢复时会从第 350 步的检查点继续。</p>

<p lang="en">The commands below follow the author’s documented example. They assume streamft 1.1.0 is installed and the local model directory <code>checkpoints/qwen0.5b_nf4</code> is ready. Use <code>--save</code> to choose the checkpoint directory and <code>--save-every 50</code> to set the interval. After an interruption, point <code>--resume</code> at the same directory. <code>--steps 2000</code> still sets the target for the entire run. If step 350 was saved and the job stopped at step 370, training resumes from the checkpoint at step 350.</p>

<p lang="zh-CN">过夜前可用同一模型和训练设置做一次短流程检查。等第一个检查点写完再停止训练，确认保存目录里有 <code>trainer_state.pt</code>，重新启动时查看训练进度是否从已保存的步数接续。作者报告的 6 GB 显卡结果来自特定配置，这里用的是发布说明里的恢复示例，未运行实测。</p>

<p lang="en">Before an overnight run, try a short save-and-resume check with the same model and training settings. Stop after the first checkpoint is written, confirm the directory contains <code>trainer_state.pt</code>, and watch the training progress after restarting to see whether it picks up from the saved step. The author’s 6 GB GPU result comes from a specific configuration. This walkthrough uses the documented resume example without an independent run.</p>
