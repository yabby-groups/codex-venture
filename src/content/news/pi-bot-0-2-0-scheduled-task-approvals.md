---
category: "agents"
summaryEn: "A missed approval pauses one step of a scheduled task. Pi Bot v0.2.0 lets you approve and run that step later, with standing permissions scoped to each task."
summaryZh: "错过审批时，Pi Bot v0.2.0 的定时任务可以继续执行其余步骤。待审批的步骤可事后补跑，长期授权也能按任务限定范围。"
tags: ["pi-bot", "scheduled-tasks", "approvals"]
titleEn: "Pi Bot 0.2.0 lets scheduled tasks continue while a step waits for approval"
titleZh: "Pi Bot 0.2.0 让定时任务跳过待审批步骤，获批后再补跑"
editorial: {"score": 75, "tier": "standard", "audience": "core"}
published: "2026-12-08T14:00:26+08:00"
sources: [{"title": "Pi Bot v0.2.0", "url": "https://github.com/w01fb0ss/PiBot/releases/tag/v0.2.0"}]
---
<p lang="zh-CN">Pi Bot 12 月 7 日发布的 v0.2.0 改了定时任务等待审批的方式。你没及时回应时，只有待审批的那一步会停下，其余步骤仍可继续。回到那张审批卡后，可以选择「允许并补跑这一步」。Android 已支持配对电脑处理审批。按发布说明，iOS 的 TestFlight 测试要等 Apple 审核通过后开放。<a href="https://github.com/w01fb0ss/PiBot/releases/tag/v0.2.0">发布说明</a></p>

<p lang="en">Pi Bot v0.2.0, released December 7, changes how scheduled tasks wait for approval. If you miss a request, the step that needs approval pauses while the others can continue. You can return to the approval card later and allow Pi Bot to run that step. Android already supports approvals from a paired phone. The release notes say iOS TestFlight access is pending Apple review. <a href="https://github.com/w01fb0ss/PiBot/releases/tag/v0.2.0">Release notes</a></p>

<p lang="zh-CN">拿定时整理文件来说，可以先用首次试运行看任务会碰哪些文件。随后只为这项任务长期放行指定文件夹里的常规整理，把删除原件留给逐次确认。审批卡默认选中「以后这个任务都允许」，所以临时批准一次删除前，要先看清选中的授权范围。已经给出的权限可以在任务卡上逐项撤回。</p>

<p lang="en">For a scheduled file cleanup, use the first run as a trial to see which files the task touches. You could then grant that task standing permission for routine sorting in one folder and keep deletion of originals subject to individual approval. The approval card defaults to allowing future runs of the task, so check the selected scope before approving a one-off deletion. You can revoke individual permissions from the task card.</p>
