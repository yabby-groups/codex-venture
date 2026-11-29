---
category: "image"
summaryEn: "A semi-automated browser prototype exports frame-level records from archived coronary imaging. In six angiographic runs, the default centerlines agreed across pipelines in four."
summaryZh: "一款半自动浏览器原型可从归档冠脉影像导出逐帧配准记录。六段造影序列中，浏览器和服务端的默认自动中心线有四段一致。"
tags: ["medical-imaging", "ivus", "image-registration"]
titleEn: "A browser prototype aligns archived coronary angiograms and ultrasound frame by frame"
titleZh: "在浏览器里把归档冠脉造影和血管内超声逐帧对齐"
editorial: {"score": 70, "tier": "standard", "audience": "vertical"}
published: "2026-11-29T17:15:53+08:00"
sources: [{"title": "Every IVUS Frame in Its Place: A Zero-Install Browser Tool for Registering Intravascular Ultrasound to the Coronary Angiogram, and a Path to Angiography-Only Plaque Imaging", "url": "https://arxiv.org/abs/2611.28089"}]
---
<p lang="zh-CN">给归档冠脉造影和血管内超声（IVUS）配对时，操作者可以在浏览器里选一帧造影作为参考、确认或描画血管中心线，再标记超声探头回撤的起止点和可见地标。11 月 24 日的 arXiv 预印本摘要介绍了这套半自动原型。按作者描述，它无需安装或上传影像，可把每帧超声对应到造影中的血管位置，按病例导出逐帧训练记录。</p>

<p lang="en">To pair archived coronary angiograms with intravascular ultrasound (IVUS), an operator can select an angiographic reference frame, confirm or trace the vessel centerline, and mark the endpoints of the ultrasound pullback along with visible landmarks. The November 24 arXiv preprint abstract describes a semi-automated prototype that, according to the authors, requires no installation or image upload. It maps each ultrasound frame to a position on the vessel and exports frame-level training records for each case.</p>

<p lang="zh-CN">作者用六段造影序列比较了浏览器和服务端流程。输入相同视频帧时，两边的分析结果逐位一致。推荐的参考帧在六段中都一致，默认自动中心线在四段中一致。这组数字衡量的是两套流程的一致性。为回顾性队列做试点时，可先安排临床标注者复核中心线与地标，并单独评估导出的逐帧配准质量。</p>

<p lang="en">The authors compared browser and server pipelines on six angiographic runs. With identical input frames, the analysis was bit-for-bit identical. The suggested reference frame agreed in all six runs, and the default automatic centerline agreed in four. These figures measure agreement between the two pipelines. For a retrospective cohort pilot, have clinical annotators review the centerlines and landmarks and assess the quality of the exported frame-level registrations separately.</p>
