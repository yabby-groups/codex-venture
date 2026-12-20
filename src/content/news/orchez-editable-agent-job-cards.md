---
category: "open-source"
summaryEn: "Orchez describes a local multi-agent workspace with editable job cards, a shared task board, and review feedback. The project is early-stage and its author does not promise good results."
summaryZh: "Orchez 用可编辑工作卡、共享任务板和审查反馈组织本地多智能体协作；项目仍处早期，作者不保证结果质量。"
tags: ["agents", "orchestration", "open-source"]
titleEn: "Orchez lets you edit an AI teammate’s job card mid-run"
titleZh: "Orchez 让你在任务运行时修改 AI 队友的工作卡"
type: "open-source"
version: "0.2"
verified: "2026-12-21"
status: "current"
tested: false
project: "129be4ea5039c701e8f945816467bb1966f9d4df240db9fedb681ac29034b9c9"
editorial: {"score": 72, "tier": "standard", "audience": "core"}
published: "2026-12-21T00:00:37+08:00"
sources: [{"title": "TanbirRamim/orchez", "url": "https://github.com/TanbirRamim/orchez"}]
---
<p lang="zh-CN">给 AI 队友分配任务后，如果职责不合适，还能在运行途中修改工作卡。开源项目 <a href="https://github.com/TanbirRamim/orchez">Orchez</a> 的 README 描述了一种本地多智能体工作方式：用户描述任务，工具提出一个团队，并为每个智能体生成包含职责、规则、交接对象和完成条件的工作卡。</p>

<p lang="en">If an AI teammate has the wrong responsibilities, Orchez says you can edit its job card while the work is underway. The README for the open-source <a href="https://github.com/TanbirRamim/orchez">Orchez</a> project describes a local multi-agent workflow: a user describes a job, and the tool proposes a team with a card for each agent’s role, rules, handoffs, and definition of done.</p>

<p lang="zh-CN">据项目文档，智能体从共享任务板领取工作、互相发送消息和审查，并根据反馈返工；每个智能体使用独立的 Git worktree，完成的工作合并到一个结果目录。用户可以暂停任务、发消息、调整工作卡或增减智能体。作者称项目仍处早期、仅供本地使用，0.2 是首个在完成运行后说明实际测试内容的版本，也不保证结果质量。以上为文档所述，本站未运行验证。</p>

<p lang="en">According to the project documentation, agents take tasks from a shared board, exchange messages, review work, and revise it in response to feedback. Each works in a separate Git worktree, with finished work merged into one result folder. Users can pause a run, send messages, edit cards, and add or remove agents. The author describes the project as early and local-only, says 0.2 is the first version to report what was actually tested after a finished run, and does not guarantee result quality. This is a documentation-based account; we have not run it.</p>
