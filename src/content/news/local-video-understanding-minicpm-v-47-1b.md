---
category: "coding"
summaryEn: "A reported offline Mac test found that MiniCPM-V 4.7-1B could describe the order of objects in a short first-person clip, but invented details and failed at time estimates."
summaryZh: "作者报告，MiniCPM-V 4.7-1B 在 Mac 离线测试中能说出短视频里的物品顺序，却编造细节，也无法估计动作时间。"
tags: ["minicpm"]
titleEn: "A local video model gets the sequence right but invents details"
titleZh: "本地模型看对了物品顺序，却编造了视频细节"
blocks: [{"kind": "notice", "text": {"en": "These results compare different question types about the same 55-second clip, as reported by Yusuke.", "zh": "以下是 Yusuke 报告的同一段 55 秒视频中不同问题类型的对照。"}, "title": {"en": "Scope of the comparison", "zh": "对照范围"}}, {"columns": [{"en": "Question type", "zh": "问题类型"}, {"en": "Reported result", "zh": "作者报告的结果"}], "kind": "comparison", "rows": [[{"en": "Order of events", "zh": "事件顺序"}, {"en": "Correctly identified the order in which the objects were picked up.", "zh": "答对物品被拿起的顺序。"}], [{"en": "Time estimate", "zh": "时间估计"}, {"en": "Could not answer approximately which second an action occurred.", "zh": "无法回答动作大约发生在第几秒。"}], [{"en": "Label text", "zh": "标签文字"}, {"en": "Invented an answer about the text.", "zh": "编造了有关文字的回答。"}], [{"en": "Object absent from the clip", "zh": "视频中不存在的物品"}, {"en": "Invented an answer about an object that never appeared.", "zh": "对从未出现的物品编造了回答。"}]], "title": {"en": "Four questions about one clip", "zh": "围绕同一视频的四类问题"}}]
type: "comparisons"
version: "MiniCPM-V 4.7-1B"
verified: "2026-12-19"
status: "current"
tested: false
editorial: {"score": 71, "tier": "standard", "audience": "core"}
published: "2026-12-19T12:08:08+08:00"
sources: [{"title": "Video Understanding with an Edge VLM: Analyzing First-Person Video for Skill Standardization with MiniCPM-V 4.7-1B", "url": "https://dev.to/yusuke_post/video-understanding-with-an-edge-vlm-analyzing-first-person-video-for-skill-standardization-with-5cd3"}]
---
<p lang="zh-CN">在一段 55 秒的头戴相机视频里，Yusuke 依次拿起胶棒、笔和眼镜盒。他报告说，在 Mac 上离线运行的 MiniCPM-V 4.7-1B 答对了拿取顺序，但对同一视频的时间、文字和物品提问暴露了不同问题。</p>

<p lang="en">In a 55-second head-mounted camera clip, Yusuke picks up a glue stick, a pen and a glasses case in that order. He reports that MiniCPM-V 4.7-1B, running offline on a Mac, identified the sequence correctly, but questions about timing, text and objects in the same clip exposed different problems.</p>

<p lang="zh-CN">这个例子提示，本地模型可以辅助整理视频事件顺序，但时间点、画面中的文字和模型声称出现的物品仍需要回看核对。Yusuke 还观察到日语回答混入中文，英语回答有时在他设定的 512 token 上限处被截断。他推测图像细节在送入语言模型前被粗略压缩，可能导致文字识别失败；这只是作者的解释，并非已证实的原因。结果来自作者对单段视频的报告，不能代表所有素材或运行配置。Yusuke 同时披露自己是 MiniCPM 全球大使。</p>

<p lang="en">The example suggests a local model could help organize the sequence of events in a video, while timestamps, visible text and claimed objects still need checking against the footage. Yusuke also observed Chinese mixed into Japanese answers, while English answers sometimes hit the 512-token limit he had set. He speculates that coarse image compression before input to the language model may explain the failure to read text; that cause has not been established. These are his reported results for one clip, not a measure of performance across videos or configurations. Yusuke also disclosed that he is a MiniCPM global ambassador.</p>
