---
category: "open-source"
summaryEn: "Riffkit's tool measures cuts, caption timing, and loudness. The timestamps give editors a way to check an assistant's interpretation against the original clip."
summaryZh: "Riffkit 的工具测量切点、字幕起止和响度。和同事讨论助手给出的剪辑节奏解读时，可以按时间点跳回原片核对。"
tags: ["riffsheet", "video-editing", "codex", "claude-code"]
titleEn: "riffsheet measures cuts and captions before Codex interprets the edit"
titleZh: "riffsheet 先量切镜和字幕时间，再让 Codex 解读剪辑节奏"
editorial: {"score": 78, "tier": "standard", "audience": "core"}
published: "2026-11-29T08:34:32+08:00"
sources: [{"title": "riffkit/riffsheet", "url": "https://github.com/riffkit/riffsheet"}]
---
<p lang="zh-CN">拆一条参考短片时，切镜发生在哪一秒、字幕停留多久，可以先交给 riffsheet 测量。Riffkit 在项目 README 中写道，这个 MIT 许可的工具还会测量响度，并把画面排好交给 Codex、Claude Code 等能运行命令和读取图片的助手。助手再根据画面解释剪辑节奏。比如，字幕是不是在切镜前消失，可以回原片核对时间点。这个间隔是否让转场显得更干脆，则是对画面的解读。</p>

<p lang="en">When breaking down a reference clip, riffsheet can measure when a cut happens and how long a caption stays on screen. In its README, Riffkit says the MIT-licensed tool also measures loudness and lays out frames for Codex, Claude Code, or another assistant that can run commands and read images. The assistant interprets the editing rhythm from those frames. You can check the timestamps against the clip to see whether a caption disappears before a cut. Whether that gap makes the transition feel sharper is a matter of interpretation.</p>

<p lang="zh-CN">Riffkit 将工具的处理流程描述为在本机运行，基础环境需要 Python 3.9 或以上和 ffmpeg 7 或以上。如果拆片还要对照一句话里的哪个词落在哪次切镜旁，就需要另配语音识别器。项目提供的可选方案是 faster-whisper 和相应的语音模型，首次配置可能需要联网下载。处理流程和依赖以项目文档为据，测量精度有待实测。<a href="https://github.com/riffkit/riffsheet">项目仓库</a></p>

<p lang="en">Riffkit describes the tool's processing as local. The base setup requires Python 3.9 or later and ffmpeg 7 or later. To see which spoken word lands next to a cut, you'll also need a speech recognizer. The project offers faster-whisper and a speech model as an option, and initial setup may require a network download. The workflow and requirements come from the project documentation. Measurement accuracy remains untested by Codex Venture. <a href="https://github.com/riffkit/riffsheet">Project repository</a></p>
