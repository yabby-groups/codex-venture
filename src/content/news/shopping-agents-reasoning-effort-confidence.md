---
category: "models"
summaryEn: "A preprint testing 10 models found that higher reasoning effort made shopping agents sound more certain, with no statistically significant improvement in product choices across three benchmarks."
summaryZh: "一项涵盖 10 个模型的预印本发现，提高推理档位显著抬高了购物助手的自报信心，但三套基准上的选品质量均未显著改善。"
tags: ["shopping-agents", "reasoning-effort", "calibration"]
titleEn: "Shopping agents grew more confident with higher reasoning effort, with no clear gain in accuracy"
titleZh: "购物助手多想一会儿更有把握，选品却没显著变好"
editorial: {"score": 76, "tier": "standard", "audience": "core"}
published: "2026-11-29T17:02:25+08:00"
sources: [{"title": "Thinking Harder Doesn't Lead to Better Choices: Reasoning Effort Increases the Confidence but Not the Correctness of LLM Shopping Agents", "url": "https://arxiv.org/abs/2611.22033"}]
---
<p lang="zh-CN">在三套商品选择基准上，把购物助手的推理档位调高，显著提高了模型对自己选择的信心，选品质量却没有显著改善。这项 arXiv 预印本的作者测试了 10 个前沿模型，任务来自 WebShop、Amazon SQID 和 Wayfair WANDS，涉及同时包含图片和文字的商品页面。<a href="https://arxiv.org/abs/2611.22033">预印本</a></p>

<p lang="en">Across three product-choice benchmarks, turning up a shopping agent’s reasoning effort significantly increased its reported confidence, while the quality of its choices showed no statistically significant improvement. The authors of the arXiv preprint tested 10 frontier models on tasks drawn from WebShop, Amazon SQID, and Wayfair WANDS, using listings with both images and text. <a href="https://arxiv.org/abs/2611.22033">Preprint</a></p>

<p lang="zh-CN">作者还把模型报出的置信度与实际答对比例作比较，发现多数模型至少在一个推理档位上校准欠佳。如果你在为购物助手设默认档位，可以用自己的选品任务检查提高档位后是否更常选对。单次比价时，则可以回到商品页，核对含运费的价格、尺寸或兼容型号。论文的结果适用于这三套基准上的商品选择任务。</p>

<p lang="en">The authors also compared the models’ confidence estimates with how often they were right. Most models were poorly calibrated at one or more reasoning levels. If you’re setting a default for a shopping assistant, check whether higher effort leads to more correct picks on your own tasks. For an individual purchase, go back to the listing to check the price with shipping, the dimensions, or the compatible model numbers. The study’s findings cover product choices on these three benchmarks.</p>
