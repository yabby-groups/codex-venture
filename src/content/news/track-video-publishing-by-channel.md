---
category: "video"
summaryEn: "StarBrook Business’s first episode reached its app on time, while a YouTube upload cap delayed distribution there. Track when the finished video is ready and when each audience can watch it."
summaryZh: "StarBrook Business 首期准时进入自家 App，YouTube 却因上传限制晚了数小时。多渠道分发可以分别记录成片就绪和各平台实际可观看的时间。"
tags: ["video-publishing", "automation", "monitoring"]
titleEn: "The show reached the app on time. YouTube came hours later"
titleZh: "节目准时进了 App，YouTube 却晚了几小时"
type: "workflows"
version: "StarBrook Business launch, 2026-11-24"
verified: "2026-11-30"
status: "current"
tested: false
editorial: {"score": 71, "tier": "standard", "audience": "adjacent"}
published: "2026-11-30T00:01:41+08:00"
sources: [{"title": "We built a pipeline that makes a market show twice a day. The first episode aired on schedule.", "url": "https://dev.to/matthew_douglas_2fa684680/we-built-a-pipeline-that-makes-a-market-show-twice-a-day-the-first-episode-aired-on-schedule-iep"}]
---
<p lang="zh-CN">2026 年 11 月 24 日，StarBrook Business 的首期 90 秒市场节目准时进了自家 App。制作方 Matthew Douglas 在 11 月 28 日的文章里写道，YouTube 遇到上传限制，两期节目都在限制解除后晚了数小时上线。定时任务把制作、存储和分发串在同一次运行中，但观众在哪个渠道能看到节目，取决于各自的发布结果。<a href="https://dev.to/matthew_douglas_2fa684680/we-built-a-pipeline-that-makes-a-market-show-twice-a-day-the-first-episode-aired-on-schedule-iep">Douglas 的原始记录</a>。</p>

<p lang="en">The first 90-second StarBrook Business market show reached its own app on schedule on November 24, 2026. In a November 28 write-up, producer Matthew Douglas says a YouTube upload cap delayed both episodes by several hours, until the cap cleared. One scheduled run handled production, storage, and distribution, but what viewers could watch still depended on the outcome for each destination. <a href="https://dev.to/matthew_douglas_2fa684680/we-built-a-pipeline-that-makes-a-market-show-twice-a-day-the-first-episode-aired-on-schedule-iep">Douglas’s original write-up</a>.</p>

<p lang="zh-CN">做类似的多渠道发布，可以给每期节目分配一个固定编号，记录计划上线时间、成片存放位置和就绪时间，再为每个渠道记录最近一次尝试、当前状态及确认上线的时间。到点后，按渠道检查观众是否已经能访问。这样，App 已上线时仍能发现 YouTube 逾期，告警也能指向具体需要处理的那一期。</p>

<p lang="en">For a similar multichannel workflow, give each episode a stable ID and record its scheduled release time, where the finished file is stored, and when it was ready. For each destination, track the latest attempt, the current status, and when availability was confirmed. After the deadline, check what viewers can access on each channel. That lets you flag an overdue YouTube release while the app version is live and identify the exact episode that needs attention.</p>

<p lang="zh-CN">为单渠道补发保留已完成的文件。重试前用节目编号和已有的渠道 记录核对是否已经上线，以免上一次上传其实成功、只是状态回写失败时重复发布。这个补发流程是从案例提炼的设计建议。Douglas 的记录只交代了延迟和最终上线，并未详述恢复机制。</p>

<p lang="en">Keep the finished file available for a retry to a single destination. Before retrying, use the episode ID and any existing channel record to check whether the upload already went live. That helps avoid duplicate posts if a previous upload succeeded but its status update failed. This retry workflow is a design suggestion drawn from the case. Douglas reports the delay and eventual publication, with few details about how the uploads recovered.</p>
