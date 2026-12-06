---
category: "coding"
summaryEn: "Copy a three-scene storyboard about offline sync into Claude Code, then use the same table on playback to check whether each drawing appears on its spoken cue."
summaryZh: "复制一份讲离线同步的三幕分镜交给 Claude Code。回看时用同一张表逐幕核对，看看图示是否在旁白念到指定词时出场。"
tags: ["explainroo", "claude-code", "readme", "documentation"]
titleEn: "Storyboard a README clip and check its timing with Explainroo"
titleZh: "用 Explainroo 给 README 短片做分镜、回看校时"
blocks: [{"kind": "notice", "text": {"en": "The three scenes illustrate an example sync flow. Adapt the narration and visuals to match what your tool actually does.", "zh": "这三幕以一种同步流程为例。旁白和图示应按你的工具实际行为调整。"}, "title": {"en": "Before you copy the storyboard", "zh": "复制分镜前"}}, {"columns": [{"en": "Narrated action", "zh": "旁白动作"}, {"en": "Cue word", "zh": "触发词"}, {"en": "Visual change", "zh": "图示变化"}, {"en": "What to check on playback", "zh": "回看验收点"}], "kind": "facts", "rows": [[{"en": "The device goes offline.", "zh": "设备断网了。"}, {"en": "offline", "zh": "断网"}, {"en": "Break the line between the device and server.", "zh": "断开设备与服务器之间的连线。"}, {"en": "The line breaks as the narrator says “offline.”", "zh": "念到「断网」时，连线才断开。"}], [{"en": "Make an edit locally.", "zh": "在本地改一处。"}, {"en": "locally", "zh": "本地"}, {"en": "Show an edit marker on the device.", "zh": "在设备一侧显示改动标记。"}, {"en": "The marker appears on the device while the line is still broken, and the server stays unchanged.", "zh": "改动标记出现时，连线仍是断开的，服务器一侧没有变化。"}], [{"en": "Reconnect to sync the edit.", "zh": "重连后同步这处改动。"}, {"en": "reconnect", "zh": "重连"}, {"en": "Restore the line between the device and server, then show the edit moving toward the server.", "zh": "恢复设备与服务器之间的连线，再让改动标记移向服务器。"}, {"en": "The line returns on “reconnect,” and the edit starts moving only after the connection is back.", "zh": "念到「重连」时恢复连线，改动标记在连线恢复后才开始移动。"}]], "title": {"en": "Three scenes to copy for a README clip about offline sync", "zh": "可复制的 README 离线同步三幕分镜"}}]
type: "workflows"
version: "Explainroo workflow as described by Vincent Schmalbach on 2026-11-27"
verified: "2026-12-07"
status: "current"
tested: false
editorial: {"score": 77, "tier": "standard", "audience": "core"}
published: "2026-12-07T00:02:44+08:00"
sources: [{"title": "Making an explainer video with Claude Code and an open-source renderer", "url": "https://dev.to/explainroo/making-an-explainer-video-with-claude-code-and-an-open-source-renderer-507b"}]
---
<p lang="zh-CN">旁白念到「重连」时，再画出设备与服务器之间的连线。按 Explainroo 作者 Vincent Schmalbach 的介绍，Claude Code 可以起草两份可编辑的文件。<code>script.md</code> 放旁白，<code>scenes.js</code> 用 JavaScript 描述图示，并指定图示在哪个词念到时出场。Explainroo 在本地渲染时用 Whisper 标记每个词在录音中的时间。<a href="https://dev.to/explainroo/making-an-explainer-video-with-claude-code-and-an-open-source-renderer-507b">Schmalbach 的工作流说明</a></p>

<p lang="en">Draw the line between the device and server when the narrator says “reconnect.” In Explainroo creator Vincent Schmalbach’s workflow, Claude Code can draft two editable files. <code>script.md</code> holds the narration, while <code>scenes.js</code> defines the drawings in JavaScript and ties their appearance to words in the script. Explainroo renders locally and uses Whisper to find when each word is spoken in the audio. <a href="https://dev.to/explainroo/making-an-explainer-video-with-claude-code-and-an-open-source-renderer-507b">Schmalbach’s workflow write-up</a></p>

<p lang="zh-CN">给 README 做第一支短片，可以只回答一个问题，比如「断网后，改动怎么同步？」复制分镜表交给 Claude Code，让它按「旁白动作」起草 <code>script.md</code>，按「触发词」和「图示变化」起草 <code>scenes.js</code>。每幕围绕一个变化。Schmalbach 建议首支短片控制在 60 到 90 秒，旁白用读起来顺口的短句。</p>

<p lang="en">Pick one question for a first README clip, such as “How do edits sync after a connection drops?” Copy the storyboard into Claude Code and ask it to draft <code>script.md</code> from the narrated actions and <code>scenes.js</code> from the cue words and visual changes. Give each scene one change to show. Schmalbach suggests aiming for 60 to 90 seconds and writing short sentences that sound natural aloud.</p>

<p lang="zh-CN">按作者说明，旁白可以由 Kokoro 生成，也可以用自己的录音。渲染后逐幕对照表格最后一列，检查画面出场时，观众是否已经听到了理解它所需的信息。图示出场太早，就先在 <code>scenes.js</code> 里试一个靠后的触发词。一句旁白挤了两个动作，就回到 <code>script.md</code> 拆句。流程依据作者的公开说明整理，本站未运行渲染器。</p>

<p lang="en">Schmalbach describes two options for the narration: generate it with Kokoro or supply your own recording. After rendering, use the last column on playback to check each scene. Has the viewer heard enough to understand the drawing when it appears? If a drawing comes in early, try a later cue word in <code>scenes.js</code>. If a line packs in two actions, split it in <code>script.md</code>. This workflow draws on the creator’s write-up. Codex Venture did not run the renderer.</p>
