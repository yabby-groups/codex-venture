---
category: "coding"
summaryEn: "One cleanup archived 556 files. Use the directories your jobs actually run in to find leftover scripts and text, then check which runs are finished before archiving."
summaryZh: "一次清理归档了 556 个文件。盘点自己的自动化任务时，从实际工作目录找起，再用任务和进程状态判断哪些文件可以归档。"
tags: ["automation", "background-jobs", "file-lifecycle"]
titleEn: "After 556 files piled up, a checklist for automation working directories"
titleZh: "一次归档 556 个文件，自动化工作目录该怎么盘点？"
type: "workflows"
version: "Workflow based on the cleanup account published on 2026-12-09"
verified: "2026-12-10"
status: "current"
tested: false
editorial: {"score": 79, "tier": "standard", "audience": "core"}
published: "2026-12-10T08:00:37+08:00"
sources: [{"title": "Three Correct Rules Filled a Directory With 556 Files", "url": "https://dev.to/eu_ti_f127c5b5d7535b7174f/three-correct-rules-filled-a-directory-with-556-files-460m"}]
---
<p lang="zh-CN">Evgenii Timofeev 记录了一次归档 556 个文件的清理，其中 335 个是 shell 脚本。他们把成串的命令写进脚本，把多行正文通过文件交给命令行工具，同时避免覆盖后台进程仍在读取的脚本。写文件解决了当时的执行问题，但每轮任务都可能留下文件。作者还提到，监视工单的脚本按工单编号命名，新增工单就可能多出一个脚本。<a href="https://dev.to/eu_ti_f127c5b5d7535b7174f/three-correct-rules-filled-a-directory-with-556-files-460m">Timofeev 的清理记录</a></p>

<p lang="en">Evgenii Timofeev recounts a cleanup that moved 556 files into an archive, including 335 shell scripts. The team put chains of commands into scripts, passed multiline text to CLI tools through files, and avoided overwriting scripts that background processes were still reading. Writing those files solved immediate execution problems, but each run could leave more behind. Watch scripts, for example, were named by issue number, so a new issue could mean another script. <a href="https://dev.to/eu_ti_f127c5b5d7535b7174f/three-correct-rules-filled-a-directory-with-556-files-460m">Timofeev’s cleanup account</a></p>

<p lang="zh-CN">做盘点时，从定时任务和后台进程实际使用的工作目录查起，把仓库外的目录也算进去。列出脚本、正文文件和日志，再用任务记录或进程状态确认哪些文件仍在使用、哪些任务已经结束。把能确认已结束的文件纳入归档约定，例如在任务结束且相关进程退出后归档，并指定由谁确认。单看文件年龄，判断不了进程是否还在读它。</p>

<p lang="en">Start your inventory in the working directories your scheduled jobs and background processes actually use, including any outside a Git repository. List the scripts, text inputs, and logs, then use job records or process status to establish which files are still in use and which belong to completed runs. Set an archive point for the latter, such as after the job finishes and its processes exit, and agree on who checks that condition. File age alone cannot tell you whether a process is still reading it.</p>
