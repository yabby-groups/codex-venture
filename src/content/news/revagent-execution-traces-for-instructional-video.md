---
category: "video"
summaryEn: "ReVAgent uses a shared program execution record to tie diagrams to individual steps in math and algorithm tutorials. The same idea gives creators a concrete way to check a storyboard."
summaryZh: "ReVAgent 用同一份程序执行记录，把数学和算法教学视频的画面对应到具体操作。创作者也可以用这份记录逐帧核对分镜。"
tags: ["revagent", "instructional-video", "keyframes"]
titleEn: "ReVAgent uses program traces to check teaching animations"
titleZh: "ReVAgent 用程序执行记录核对教学动画"
editorial: {"score": 75, "tier": "standard", "audience": "core"}
published: "2026-11-29T21:46:10+08:00"
sources: [{"title": "ReVAgent: Multi-Agent Reasoning-Intensive Video Generation", "url": "https://arxiv.org/abs/2611.30163"}]
---
<p lang="zh-CN">排序教学动画即使顺利渲染，也可能在旁白说「交换这两个元素」时换错位置。Yehui Yang 等人在 11 月 23 日提交的 ReVAgent 预印本中，让解题和制作画面的代理共用同一份解题程序执行记录。画面可以复用程序中的中间结果和构造，渲染后的关键帧也会被检查，用来判断该修改解法还是画面。</p>

<p lang="en">A sorting animation can render successfully and still swap the wrong elements when the narrator says “swap these two.” In the ReVAgent preprint submitted on November 23, Yehui Yang and colleagues have the agents that solve the problem and build the visuals share a record of the solution program’s execution. Scenes can reuse intermediate results and constructions from the program, and the framework checks rendered keyframes to guide revisions to the solution or the visuals.</p>

<p lang="zh-CN">作者用人工评分校准了一个多模态评审模型，并将其用于数学和算法教学视频。作者报告，受评样例中的图示能呈现关键操作如何导向下一步。做排序分镜时，可以借用这个做法：从程序取出每次交换前后的数组，让旁白和关键帧都引用这份记录，再对照画面核查被交换的元素及其位置。<a href="https://arxiv.org/abs/2611.30163">ReVAgent 预印本</a></p>

<p lang="en">The authors calibrated a multimodal judge against human ratings and used it to assess math and algorithm tutorials. They report that diagrams in the evaluated samples showed how key operations led to the next state. For a sorting storyboard, pull the array states before and after each swap from the program, use that record for both narration and keyframes, and then check which elements moved and where they landed. <a href="https://arxiv.org/abs/2611.30163">ReVAgent preprint</a></p>
