---
category: "coding"
summaryEn: "A small submission ledger gives the next upload run somewhere to start. Track each destination separately and check uncertain submissions before retrying."
summaryZh: "用一张台账接上次的上传进度。同一份素材按目标平台分别登记，重试前先核对状态不明的提交。"
tags: ["automation", "batch-uploads", "asset-management"]
titleEn: "Rerun an asset batch from the upload ledger"
titleZh: "重跑素材上传批次，从台账里的待提交项开始"
type: "workflows"
version: "Author workflow published 2026-12-03"
verified: "2026-12-04"
status: "current"
tested: false
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2026-12-04T00:00:25+08:00"
sources: [{"title": "I Logged What Sold. Then I Aimed the Next Batch.\"**", "url": "https://dev.to/revanzart/i-logged-what-sold-then-i-aimed-the-next-batch-npj"}]
---
<p lang="zh-CN">重跑素材上传脚本前，先查“这张图发到这个平台了吗”。Muhamad Revanza Rafif Hamdani 回忆，管线里曾积了 1,860 份素材，其中 1,077 份被标为就绪或已提交。他仍很难按平台确认某个文件到底发没发。于是他加了一个台账脚本 <code>upload_tracker.py</code>，用 <code>pending</code> 列出待办，<code>done</code> 标记已提交项，<code>status</code> 查看状态。<a href="https://dev.to/revanzart/i-logged-what-sold-then-i-aimed-the-next-batch-npj">作者原文</a></p>

<p lang="en">Before rerunning a batch upload, ask whether each asset has already gone to its intended platform. Muhamad Revanza Rafif Hamdani recalls having 1,860 assets in his pipeline, with 1,077 marked ready or submitted, while still struggling to tell where an individual file had actually been sent. He added a ledger script, <code>upload_tracker.py</code>, with three operations. <code>pending</code> lists work still due, <code>done</code> records a submission, and <code>status</code> shows where things stand. <a href="https://dev.to/revanzart/i-logged-what-sold-then-i-aimed-the-next-batch-npj">Original write-up</a></p>

<p lang="zh-CN">把这个做法用到多平台提交时，可以给每个“素材 ID ＋ 目标平台”组合建一条记录。每次开跑先取待提交项，平台确认接收后再标记完成。如果上传中断，尤其是平台可能已接收、本地却来不及写入的情况，先查平台记录再重试。原文记述了台账的三个操作。按平台建记录和对账是把这套做法用到中断重跑时的建议。</p>

<p lang="en">For a multi-platform batch, keep one entry per asset ID and destination. Start each run from the pending entries and mark each complete after the platform acknowledges receipt. If a run stops and the platform may have received a file before the local entry was updated, check the platform’s record before retrying. The source describes the ledger’s three operations. The per-destination entries and reconciliation step are a way to apply that pattern to interrupted runs.</p>
