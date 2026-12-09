---
category: "agents"
summaryEn: "A private Git repository can carry the prompt, output, and retry notes for an OCR batch, provided the coordinating machine can fetch them before the worker goes away."
summaryZh: "用私有 Git 仓库交接 OCR 批任务时，把实际用过的提示词、产物和待重跑清单一起留给汇总端。"
tags: ["claude-code", "git", "batch-processing"]
titleEn: "What to push to Git before tearing down a rented GPU"
titleZh: "回收临租 GPU 前，哪些文件得先推到 Git"
blocks: [{"kind": "notice", "text": {"en": "This example adapts the directory roles in amado2k5’s account. It uses generic worker names and shows only the handoff files.", "zh": "这个示例沿用 amado2k5 文中各目录的用途，以通用机器名展示交接文件。"}, "title": {"en": "An example handoff for one worker", "zh": "一台工作机器的交接示例"}}, {"code": "worker-01/\n├── inbox/\n│   └── tasks/\n│       └── task-017.md\n├── prompts/\n│   └── task-017.md\n├── results/\n│   └── task-017.txt\n└── outbox/\n    └── results/\n        └── task-017.md", "file": "", "kind": "code", "language": "text", "title": {"en": "Task, prompt, output, and handoff record", "zh": "任务、提示词、产物和交接记录"}}]
type: "workflows"
version: "File-based batch handoff described on 2026-12-06"
verified: "2026-12-09"
status: "current"
tested: false
editorial: {"score": 78, "tier": "standard", "audience": "core"}
published: "2026-12-09T16:05:32+08:00"
sources: [{"title": "How to Let Claude Run a Fleet for You: Rented GPUs, a Mac, a Windows Laptop and One Private Git Repo", "url": "https://dev.to/amado2k5/how-to-let-claude-run-a-fleet-for-you-rented-gpus-a-mac-a-windows-laptop-and-one-private-git-repo-502k"}]
---
<p lang="zh-CN">临租 GPU 要回收时，负责汇总的机器得能从远端仓库找到这次任务的产物和交接记录。amado2k5 在 12 月 6 日发表的文章中描述了自己的做法。Mac 负责协调和汇总，Windows 电脑在后台处理任务，临租 GPU 一次跑一个任务。机器之间只通过一个私有 Git 仓库交换文件，每台机器有自己的任务收件箱、结果发件箱和提示词目录。<a href="https://dev.to/amado2k5/how-to-let-claude-run-a-fleet-for-you-rented-gpus-a-mac-a-windows-laptop-and-one-private-git-repo-502k">amado2k5 的原文</a></p>

<p lang="en">Before tearing down a rented GPU instance, the machine doing the merge needs to be able to find the output and its handoff record in the remote repository. In a December 6 write-up, amado2k5 describes a Mac coordinating and merging, a Windows laptop processing jobs in the background, and rented GPUs taking one job at a time. A private Git repository is the sole channel between machines, with a task inbox, a results outbox, and a prompts directory for each worker. <a href="https://dev.to/amado2k5/how-to-let-claude-run-a-fleet-for-you-rented-gpus-a-mac-a-windows-laptop-and-one-private-git-repo-502k">amado2k5’s original write-up</a></p>

<p lang="zh-CN">借用这套目录时，可以用同一个任务编号串起输入、实际用过的提示词和产物。跑完一批 OCR 后，在发件箱里记下哪些输入已经处理、结果在哪个文件、哪些输入还得重跑。只完成一部分时，优先保留能单独合并的产物，或下台机器确实能接着用的中间文件。回收实例前，把交接记录和它引用的仓库内文件一起提交并推送，再从汇总端确认能拉到对应提交。</p>

<p lang="en">If you borrow the layout, use one task ID to tie together the inputs, the prompt actually used, and the output. After an OCR batch, put a note in the outbox listing which inputs were processed, where the result lives, and which inputs need another run. For a partial batch, keep outputs the coordinator can merge independently or intermediate files the next worker can actually resume from. Before teardown, commit and push the handoff note with the repository files it references, then confirm that the coordinating machine can fetch the commit.</p>

<p lang="zh-CN">这套交接适合输入和产物都能落盘回传的批任务。目录和分工来自作者的公开自述，仓库本身是私有的。示例中的回收前核对是根据其设计整理的操作建议。</p>

<p lang="en">This handoff fits batch jobs whose inputs and outputs can be saved and transferred as files. The layout and machine roles come from the author’s public account, and the repository is private. The pre-teardown check is an adaptation of the design.</p>
