---
category: "audio"
summaryEn: "The local dubbing tool offers controls for speakers with similar voices. When people talk over each other, its documented behavior is to use the first speaker’s voice."
summaryZh: "masis-dub 提供参数和脚本来处理音色相近的说话人。遇到抢话，文档说明配音会采用先开口者的音色。"
tags: ["dubbing", "speaker-identification", "open-source"]
titleEn: "When masis-dub hears two speakers as one"
titleZh: "用 masis-dub 给访谈配音，先听两个人会不会被认成一个"
editorial: {"score": 77, "tier": "standard", "audience": "core"}
published: "2026-12-13T18:00:15+08:00"
sources: [{"title": "masis-ai/masis-dub", "url": "https://github.com/masis-ai/masis-dub"}]
---
<p lang="zh-CN">给一段访谈换语种时，两位嘉宾音色相近，masis-dub 可能会把他们认成同一个人。这款 Apache 2.0 项目可以在自己的机器上为视频生成外语配音，并尝试保留原说话人的音色。项目文档给出了三种处理误合并的办法：指定说话人数、调整区分说话人的阈值，或提供脚本。<a href="https://github.com/masis-ai/masis-dub">项目文档</a></p>

<p lang="en">When dubbing an interview with masis-dub, two guests with similar voices can be grouped as one speaker. The Apache 2.0 project runs on your own machine and aims to retain the original voices in the new language. Its README lists three ways to address mistaken grouping: specify the speaker count, adjust the threshold for distinguishing speakers, or supply a script. <a href="https://github.com/masis-ai/masis-dub">Project documentation</a></p>

<p lang="zh-CN">如果手头有获准配音的素材，可以先挑一段两人轮流说话、音色又相近的片段，再选一段抢话的片段。前一段可以用来听参数或脚本是否纠正了音色归属。后一段值得单独复核，因为文档说明，同一句里有人同时说话时，工具会采用先开口者的音色。这里依据项目文档，未实际试配。</p>

<p lang="en">For footage you’re authorized to dub, start with one clip where similar-sounding speakers take turns and another where they talk over each other. Use the first to listen for whether the settings or a script restore the right voice to each speaker. Review the second separately because the README says that an overlapping line takes the voice of whoever spoke first. This account is based on the documentation, without a dubbing run.</p>
