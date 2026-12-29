---
category: "video"
summaryEn: "JingXu uses silent timing cards to preview a shot timeline before revisions, without requiring a GPU for the offline preview."
summaryZh: "镜序用静音计时卡先检查分镜节奏，离线试片无需显卡。"
tags: ["video", "storyboarding", "open-source"]
titleEn: "Preview a shot timeline offline with JingXu’s silent timing cards"
titleZh: "先用静音计时卡试片，再逐镜修改"
editorial: {"score": 72, "tier": "standard", "audience": "core"}
published: "2026-12-30T04:00:53+08:00"
sources: [{"title": "zmbeacon/JingXu", "url": "https://github.com/zmbeacon/JingXu"}]
---
<p lang="zh-CN"><a href="https://github.com/zmbeacon/JingXu">镜序</a>提供一种先看节奏再修改镜头的工作方式：把定稿拆成时间线，用静音计时卡离线试片，再决定哪些镜头需要返修。项目 README 称，它支持拆分 1 至 30 分钟的时间线、剪辑已有素材并导出带字幕的视频，也可单独通过 Python 运行。</p>

<p lang="en"><a href="https://github.com/zmbeacon/JingXu">JingXu</a> offers a way to review pacing before revising individual shots: split a finished script into a timeline, preview it offline with silent timing cards, then choose what to change. Its README describes timelines of 1–30 minutes, editing existing footage and exporting subtitled video; it can also run independently in Python.</p>

<p lang="zh-CN">项目推荐从 1.1.0 正式版开始，需要 Python 3.10 或更新版本、FFmpeg 和 ffprobe；离线试片无需本地显卡或 Google 登录。作者称离线试片、已有素材剪辑、审片和返修已经验证，但 Colab、Google Drive 和 MiniMax H3 接入仅做过本地模拟，真实模型画质、速度、显存占用和费用仍未验证。发行包不含模型权重。</p>

<p lang="en">The project recommends starting with the 1.1.0 release. It requires Python 3.10 or later, FFmpeg and ffprobe; an offline preview needs neither a local GPU nor a Google login. The author says offline previews, editing existing footage, review and revisions have been validated, while Colab, Google Drive and MiniMax H3 integrations have only been simulated locally. Real model quality, speed, memory use and costs remain unverified, and the release does not include model weights.</p>
