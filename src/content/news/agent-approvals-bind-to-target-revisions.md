---
category: "agents"
summaryEn: "A preprint documents one approved deferred write that overwrote a newer revision, showing where queued agent edits need a version check."
summaryZh: "一篇预印本记录了一次已获批准的延后写入覆盖较新版本的案例，给跨会话排队的 Agent 编辑操作指出了版本校验的位置。"
tags: ["agent-runtimes", "human-approval", "concurrency"]
titleEn: "An approved agent edit still needs a revision check when it writes"
titleZh: "Agent 编辑已经获批，提交时仍要核对用户审阅的版本"
editorial: {"score": 85, "tier": "featured", "audience": "core"}
published: "2026-11-30T14:32:35+08:00"
sources: [{"title": "Consumer-Time Validity in Stateful AI Runtimes: Verifying Recovered State and Deferred Authority", "url": "https://arxiv.org/abs/2611.29004"}]
---
<p lang="zh-CN">一项写入已经获批，等到 Agent 执行时，目标却有了更新的版本。Guijia Zhang 等人在 11 月 21 日提交的预印本中报告，在他们研究的一个多会话审批运行时，一次获准执行的延后写入覆盖了较新的版本。作者据此提出，在执行端使用授权时重新核对它是否仍然有效。<a href="https://arxiv.org/abs/2611.29004">预印本</a></p>

<p lang="en">A write can be approved while the agent is still waiting to run it. By the time it runs, the target may have a newer revision. In a preprint submitted November 21, Guijia Zhang and colleagues report one authorized deferred write that overwrote a newer revision in a multi-session approval runtime they studied. The authors propose checking whether the authorization still applies at the point of execution. <a href="https://arxiv.org/abs/2611.29004">Preprint</a></p>

<p lang="zh-CN">对允许跨会话排队的文件编辑或记录更新，可以把批准绑定到用户审阅时的目标版本，并把版本匹配设为写入的提交条件。这样，校验与提交之间即使有别的更新，旧批准也无法写入新版本。版本不匹配时暂停该操作，让用户看过变化后重新确认。</p>

<p lang="en">For file edits or record updates queued across sessions, bind approval to the target revision the user reviewed and make a matching revision a condition of the write. That keeps an intervening update from slipping between validation and commit. If the revision differs, pause the action so the user can review the change before approving again.</p>
