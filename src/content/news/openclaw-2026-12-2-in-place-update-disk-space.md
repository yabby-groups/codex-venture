---
category: "agents"
summaryEn: "OpenClaw 2026.12.2 removes the full state copy from in-place updates, a concrete change for hosts where the copy stalled a previous upgrade."
summaryZh: "OpenClaw 2026.12.2 省去了原地更新时完整复制状态的要求。此前因放不下这份副本而卡住的设备，现在少了一项磁盘开销。"
tags: ["openclaw", "self-hosting", "updates"]
titleEn: "OpenClaw drops the full state copy from in-place updates"
titleZh: "OpenClaw 原地更新省去整份状态复制"
editorial: {"score": 69, "tier": "standard", "audience": "core"}
published: "2026-12-04T10:00:05+08:00"
sources: [{"title": "openclaw 2026.12.2", "url": "https://github.com/openclaw/openclaw/releases/tag/v2026.12.2"}]
---
<p lang="zh-CN">OpenClaw 2026.12.2 于 12 月 3 日发布。按项目发布说明，原地更新现在省去了完整复制一份现有状态的要求。如果上次在小容量 VPS 或家用设备上升级时，恰好卡在为这份副本腾空间，这个版本去掉了那项开销。</p>

<p lang="en">OpenClaw released 2026.12.2 on December 3. According to the release notes, an in-place update now requires one less thing on disk: a full copy of the existing state. If making room for that copy held up your last upgrade on a small VPS or home server, this release removes that expense.</p>

<p lang="zh-CN">是否重试，可以先看上次失败是否发生在复制状态这一步。剩余空间仍要按实际设备检查，备份则按自己的恢复需求保留。发布说明还提到，插件公告现在可以继续显示，但不会再卡住更新收尾。</p>

<p lang="en">If you’re deciding whether to retry, check whether the previous attempt failed while copying state. Check free space on the host and keep whatever backup you’d need to restore it. The release notes also say plugin advisories can no longer hold up the final stage of the update.</p>
