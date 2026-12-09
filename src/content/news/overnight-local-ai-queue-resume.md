---
category: "coding"
summaryEn: "For batch jobs on one local workstation, use per-job output files to decide what to rerun and a finish marker to tell whether the queue reached the end of the list."
summaryZh: "在一台工作站上过夜跑批时，用逐项保存的输出判断哪些任务要补跑，用日志里的结束标记判断队列是否走完。"
tags: ["local-ai", "python", "batch-processing"]
titleEn: "How to tell where an overnight local AI queue stopped"
titleZh: "本地 AI 队列跑了一夜，早上从哪项接着跑？"
type: "workflows"
version: "2026-12-09 write-up on a single-machine Python queue"
verified: "2026-12-10"
status: "current"
tested: false
editorial: {"score": 78, "tier": "standard", "audience": "core"}
published: "2026-12-10T00:03:21+08:00"
sources: [{"title": "Running an Overnight Local-AI Job Queue Without Waking Up to a Stuck Script", "url": "https://dev.to/freeche/running-an-overnight-local-ai-job-queue-without-waking-up-to-a-stuck-script-22j1"}]
---
<p lang="zh-CN">早上先看日志里有没有昨晚那次运行的结束标记，再对照任务清单和输出目录。如果没有结束标记，就从最后一条日志找线索。要决定哪些任务需要补跑，还得逐项看输出是否已保存、内容是否完整。Lukas Cheek 在 2026 年 12 月 9 日发表的实践记录里，用这套办法管理单机上的 Python 队列。<a href="https://dev.to/freeche/running-an-overnight-local-ai-job-queue-without-waking-up-to-a-stuck-script-22j1">原文</a></p>

<p lang="en">In the morning, look for a finish marker from last night’s run, then compare the job list with the output directory. If the marker is missing, the last log entry gives you a place to start. To decide what to rerun, check which jobs saved an output and whether those files are complete. Lukas Cheek described this approach to running a Python queue on one machine in a December 9, 2026, write-up. <a href="https://dev.to/freeche/running-an-overnight-local-ai-job-queue-without-waking-up-to-a-stuck-script-22j1">Original write-up</a></p>

<p lang="zh-CN">沿用作者的做法，把标题和提示词放进 <code>jobs.json</code>。用本地客户端的单次运行模式从标准输入传入提示词，为每项任务新开一个会话，避免上一项的对话进入下一项的上下文。等当前任务返回并保存回复，再派发下一项。为每项任务固定一个输出路径，让重启后的队列能找到同一份文件。</p>

<p lang="en">Following Cheek’s design, put each job’s title and prompt in <code>jobs.json</code>. Pass the prompt to the local client on standard input in single-run mode, with a fresh session for each job so the previous conversation stays out of its context. Save the reply before dispatching the next job. Give each job a stable output path so the queue can find the same file after a restart.</p>

<p lang="zh-CN">落地时，可以在派发前记下任务名，保存后再记一条，等队列走完整份清单才写结束标记。Cheek 的重跑规则是跳过已有输出文件的任务。沿用这条规则时，如果日志停在某项的开始记录，而目录里已经有同名文件，先打开检查。确认文件只写了一部分时，把它移出预期路径，再让队列补跑。具体客户端命令取决于你使用的工具。</p>

<p lang="en">Log the job name before dispatch and record when its output has been saved. Write the finish marker once the queue reaches the end of the list. Cheek’s rerun rule skips jobs that already have output files. If the log ends at a job’s start entry and its file is already there, open it before resuming. If the file is partial, move it out of the expected path so the queue picks up that job again. The exact client command depends on the tool you use.</p>

<h2><span lang="zh-CN">示例：恢复一条有三项任务的队列</span><span lang="en">Example: recovering a three-job queue</span></h2>

<p lang="zh-CN">假设队列依次整理三份笔记，每项输出一份摘要。中断时，最后一条日志写着「开始任务 02」，当次运行没有结束标记。打开已有输出，再逐项决定怎么处理。</p>

<p lang="en">Suppose the queue summarizes three sets of notes in order, with one file per job. When the run stops, its last log entry says “Started job 02,” and there is no finish marker for that run. Open the files that exist and decide what to do with each job.</p>

<ul><li><span lang="zh-CN">任务 01 的 <code>01.md</code> 已写完。留在原处，重启时会跳过这一项。</span><span lang="en">Job 01 has a complete <code>01.md</code>. Leave it in place so the queue skips that job on restart.</span></li><li><span lang="zh-CN">任务 02 的 <code>02.md</code> 在一句话中间截断。把它移出预期路径，重启时才会补跑这一项。</span><span lang="en">Job 02’s <code>02.md</code> cuts off mid-sentence. Move it out of the expected path so the queue reruns that job.</span></li><li><span lang="zh-CN">任务 03 的 <code>03.md</code> 还没生成。没有文件要移动，重启后会在任务 02 保存结果后运行任务 03。</span><span lang="en">Job 03 has no <code>03.md</code>. There’s no file to move. After the restart, job 03 runs once job 02 has saved its output.</span></li></ul>

<p lang="zh-CN">补跑后，打开新生成的 <code>02.md</code> 和 <code>03.md</code>，按各自的提示词检查摘要是否完整，再确认 <code>01.md</code> 仍在原处。最后，在这次重启的日志里找到结束标记，确认队列走完了清单。</p>

<p lang="en">After the rerun, open the new <code>02.md</code> and <code>03.md</code> and check each summary against its prompt for completeness. Confirm that <code>01.md</code> is still in place. Then look for the finish marker in the log for the restarted run to confirm the queue reached the end of the list.</p>
