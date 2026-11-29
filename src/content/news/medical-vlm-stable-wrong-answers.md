---
category: "models"
summaryEn: "Medical vision-language models can repeat a wrong yes-or-no answer even after the patient image is removed. A preprint tests whether changing the image offers a better reliability signal than repeated agreement."
summaryZh: "移除患者图像后，医疗视觉语言模型仍可能稳定地答错是非题。一篇预印本检验了改变图像能否比反复采样的一致性更好地提示答案是否可靠。"
tags: ["medical-vlm", "evaluation", "visual-evidence"]
titleEn: "Remove the patient image and a medical VLM can still repeat the same wrong answer"
titleZh: "拿掉患者图像，医疗视觉模型仍可能重复同一个错答"
editorial: {"score": 80, "tier": "standard", "audience": "adjacent"}
published: "2026-11-29T16:46:01+08:00"
sources: [{"title": "Rethinking Closed-Ended Medical VLM Evaluation: From Stable Wrongness to Counterfactual Answer Sensitivity", "url": "https://arxiv.org/abs/2611.29592"}]
---
<p lang="zh-CN">一项封闭式医疗问答研究发现，视觉语言模型答错是非题时，即使移除或换错患者图像，也可能高置信地重复原来的错答。对把多次采样的一致性当作复核信号的评测来说，这类错误尤其容易漏掉。</p>

<p lang="en">A study of closed-ended medical question answering found that vision-language models can confidently repeat the same wrong yes-or-no answer after the patient image is removed or replaced with a mismatched one. Errors like these can slip past evaluations that rely on agreement across repeated samples.</p>

<p lang="zh-CN">预印本作者提出「反事实答案敏感性」（CAS），用纯文本、全黑图像和受损图像等条件，检查模型在原有视觉证据失效时是否调整答案。在 7 个模型、3 套基准的评估中，作者报告 CAS 在所有受测设置下都优于作为对照的采样稳定性方法。评测团队可以给同一批是非题加入原图、无图和错配图三组对照，查看一致作答是否伴随对图像证据的依赖。论文的结果范围是基准评测。</p>

<p lang="en">The preprint’s authors propose Counterfactual Answer Sensitivity (CAS), which tests whether an answer responds to changes that invalidate the original visual evidence, using conditions such as text-only input, black images, and corrupted images. Across seven models and three benchmarks, the authors report that CAS outperformed the sampled-answer stability methods they compared it with in every evaluated setting. Evaluation teams can pair the original images with no-image and mismatched-image controls to see whether repeatable answers also depend on the visual evidence. The reported results cover benchmark evaluations.</p>
