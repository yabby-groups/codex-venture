---
category: "models"
summaryEn: "A preprint separates the value of matching resolutions to individual images from the effect of how often each resolution is used. With task labels available, a lookup table scored higher and reduced latency on the tested 7B setup."
summaryZh: "一篇预印本拆开了逐图选择分辨率的收益与分辨率使用频率的影响。在请求带任务标签的 7B 实验中，查表方案得分更高、延时更低。"
tags: ["vision-language-models", "inference", "visual-token-routing"]
titleEn: "A task lookup table beat per-image resolution routing in two vision QA tests"
titleZh: "两项视觉问答评测中，按任务查分辨率比逐图路由更快、得分更高"
editorial: {"score": 75, "tier": "standard", "audience": "vertical"}
published: "2026-11-29T16:15:53+08:00"
sources: [{"title": "Separating Action Allocation from Image Matching in Visual Token Routing", "url": "https://arxiv.org/abs/2611.29477"}]
---
<p lang="zh-CN">请求自带任务标签时，一张按任务配置的分辨率表在作者的实验中跑赢了逐图路由。在等权的 ChartQA 和 TextVQA 评测里，Qwen2.5-VL-7B 使用任务表后，比离散路由器高 1.92 分，每个完整请求平均节省 31.76 毫秒。<a href="https://arxiv.org/abs/2611.29477">论文记录</a></p>

<p lang="en">When requests arrived with task labels, a table that set resolution by task beat an image-by-image router in the authors’ experiment. With ChartQA and TextVQA weighted equally, the table scored 1.92 points higher than the discrete router on Qwen2.5-VL-7B and saved an average of 31.76 milliseconds per complete request. <a href="https://arxiv.org/abs/2611.29477">Paper record</a></p>

<p lang="zh-CN">作者固定每类任务中各动作的使用次数，再随机交换图片和动作的配对，以单独衡量逐图选择的价值。7B 模型的逐图匹配带来 1.71 分收益，路由器的动作频率相对任务表则损失 3.95 分。如果你的服务也能提前识别图表问答和图片文字问答，可以先测任务表，再用同样的随机对照检查逐图选择能多带来多少收益。</p>

<p lang="en">The authors isolated the value of per-image selection by holding action counts fixed within each task and randomly reassigning those actions to images. For the 7B model, matching added 1.71 points, while the router’s action frequencies cost 3.95 points relative to the task table. If your service already distinguishes chart questions from questions about text in images, you can benchmark a task table first and use the same randomized control to measure what per-image selection adds.</p>
