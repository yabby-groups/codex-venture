---
category: "models"
summaryEn: "A 2,728-example dataset distinguishes obvious image QA errors from those that are hard for people to catch. A training method improved accuracy on the harder questions across three models."
summaryZh: "一套包含 2,728 条样例的数据集区分了看图问答中容易发现和容易漏掉的错。作者的训练方法在三种模型上都提高了难核验题的准确率。"
tags: ["multimodal-models", "visual-qa", "hallucinations"]
titleEn: "A benchmark for the image QA errors reviewers tend to miss"
titleZh: "看图问答里人工容易漏掉的错，可以单独测"
editorial: {"score": 79, "tier": "standard", "audience": "core"}
published: "2026-11-29T05:15:55+08:00"
sources: [{"title": "More Powerful, Less Verifiable? Mitigating Hard-to-Verify Hallucinations in MLLM's Reinforcement Learning", "url": "https://arxiv.org/abs/2611.32055"}]
---
<p lang="zh-CN">两条看图问答都答错了，其中一条可能一眼就能驳回，另一条却容易通过人工复核。11 月 25 日公布的一篇预印本用 2,728 条基于图像的样例区分这两类错误。作者在强化学习中对人更难核验的问题加重答错的代价。在三种基础模型上，采用这一方法的 DAPO-V 在难核验题上的准确率比只优化准确率的 DAPO 高 5.78 至 9.72 个百分点。</p>

<p lang="en">Two answers about an image can both be wrong, yet one may be obvious and the other may slip past a reviewer. A preprint announced November 25 distinguishes those cases using 2,728 image-grounded examples. The authors gave wrong answers a larger penalty during reinforcement learning when the question was harder for people to verify. Across three base models, their DAPO-V method scored 5.78 to 9.72 percentage points higher on hard-to-verify questions than DAPO trained for accuracy alone.</p>

<p lang="zh-CN">作者另做了一项盲测，参与者更容易识别 DAPO-V 输出中的幻觉，这次的比较对象是基础模型。负责抽检截图、产品图或图表问答的团队，可以在抽检表上同时记录复核员是否发现错误，以及事后核对的结果。这样就能单独统计反复漏过人工复核的错误，看看哪些题值得多分配一些复核时间。</p>

<p lang="en">In a separate blinded study, participants more readily spotted hallucinations in DAPO-V outputs than in outputs from the base model. Teams auditing answers about screenshots, product images, or charts can record both whether reviewers spotted an error and what a subsequent check established. That makes it possible to count errors that repeatedly slip through and see which questions warrant more review time.</p>
