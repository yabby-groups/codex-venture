---
category: "models"
summaryEn: "QGVM uses the question to decide what an image needs to reveal to a cloud model. The authors’ geolocation test shows how much location information can survive that filtering."
summaryZh: "QGVM 在图片上传前按问题决定保留哪些细节。作者的地理定位实验也测出了处理后仍然存在的位置泄漏。"
tags: ["vision-language-models", "privacy", "research"]
titleEn: "The question can tell you where to crop before uploading a photo"
titleZh: "发图给 AI 前，先按问题决定截哪一块"
editorial: {"score": 87, "tier": "featured", "audience": "core"}
published: "2026-11-29T13:16:11+08:00"
sources: [{"title": "Query-Guided Visual Minimization for Selective Disclosure to Cloud VLMs", "url": "https://arxiv.org/abs/2611.32302"}]
---
<p lang="zh-CN">同一张票据，问总额时可以只截金额栏。要核对开票方，再把抬头留在截图里。Pedram Zaree 等人在 11 月 24 日提交的 QGVM 预印本里，把这个选择交给上传前的本地处理：一边定位问题需要的视觉内容，一边独立列出图中的敏感信息，再决定哪些内容需要保留。作者还用成对问题测试同一处敏感信息能否按需保留或遮挡。<a href="https://arxiv.org/abs/2611.32302">arXiv 预印本</a></p>

<p lang="en">On the same receipt, a question about the total may need only a crop of the amount. A question about the issuer calls for keeping the header. In the QGVM preprint submitted on November 24, Pedram Zaree and colleagues make that decision locally before upload. The framework locates the visual evidence needed for the query, separately inventories sensitive information, and then decides what to retain. The authors also use paired questions to test whether the same sensitive detail is kept or suppressed as needed. <a href="https://arxiv.org/abs/2611.32302">arXiv preprint</a></p>

<p lang="zh-CN">作者报告，使用 GPT-6.1 Sol 回答 DoxBench 问题时，QGVM 的答对率为 85.3%，对照方法 PGP 为 77.5%。在另一项地理定位测试中，单独提示的 Sol 将照片定位到真实位置 1 公里内的成功率，从原图的 25.7% 降到处理后的 5.8%。手动上传时也可以按同样的顺序做判断。先写清问题，再圈出回答必需的区域，在本地裁切或遮挡其余内容。若拍摄地点也需要保密，还要检查留下的画面里有没有可辨认的环境线索。</p>

<p lang="en">With GPT-6.1 Sol answering DoxBench questions, the authors report 85.3% accuracy for QGVM and 77.5% for the PGP baseline. In a separate geolocation test, a separately prompted Sol placed 25.7% of the original images within one kilometer of their true location, compared with 5.8% of the processed images. You can follow the same order when uploading by hand. Write the question first, identify the region needed to answer it, then crop or mask the rest locally. If the location itself is sensitive, check the remaining image for recognizable features of the surroundings.</p>
