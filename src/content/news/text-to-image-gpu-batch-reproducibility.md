---
category: "image"
summaryEn: "A six-model preprint study finds that moving an image out of a batch can change the output with the prompt and seed held fixed. Save the original batch settings when handing off an image to be reproduced."
summaryZh: "一项覆盖六个文生图模型的预印本研究发现，固定提示词和种子后，把目标图移出批次仍可能改变结果。交接需要复现的成图时，原批次设置也值得保存。"
tags: ["text-to-image", "reproducibility", "gpu"]
titleEn: "The same seed can produce a different image outside the batch"
titleZh: "同一个种子，批量出图改成单张重跑也可能变样"
blocks: [{"kind": "notice", "text": {"en": "Save the prompt, seed, model and version, precision or quantization, GPU model, batch size, and the inputs in their original order, including the position of the image you want to reproduce.", "zh": "保存提示词、随机种子、模型及版本、数值精度或量化方式、GPU 型号、批次大小，以及批次中各项输入的原始顺序和目标图的位置。"}, "title": {"en": "What to save with a generated image", "zh": "交接成图时一起保存的设置"}}]
editorial: {"score": 84, "tier": "standard", "audience": "core"}
published: "2026-11-29T16:32:12+08:00"
sources: [{"title": "Reproducible by Seed? Not on GPUs: Batch-Dependent Non-Determinism in Text-to-Image Models", "url": "https://arxiv.org/abs/2611.30545"}]
---
<p lang="zh-CN">把一张在批次里生成的图改成单张重跑，即使提示词和随机种子相同，构图也可能变。11 月 24 日公告的 arXiv 预印本 v2 报告，一个采用 bf16 的自回归文生图模型在贪心解码下，单张与批量输出的结构相似度低至 0.229。另一个采用 bf16 的扩散模型则保持在 0.96–0.98，但测试中的每张图仍有变化。 <a href="https://arxiv.org/abs/2611.30545">arXiv 预印本</a></p>

<p lang="en">Rerun a batched image on its own and the composition can change even with the same prompt and seed. In the second version of an arXiv preprint announced on November 24, the authors report that structural similarity between solo and batched outputs fell to 0.229 for one bf16 autoregressive text-to-image model using greedy decoding. A bf16 diffusion model stayed within 0.96–0.98, though every image in that test still changed. <a href="https://arxiv.org/abs/2611.30545">arXiv preprint</a></p>

<p lang="zh-CN">作者测试了六个文生图模型，覆盖四种数值精度或量化设置和三种 GPU，报告的重放对照均逐位一致。需要复现一张选定的图时，可以先在原 GPU 和原设置下重跑整个批次，再把目标图单独生成一次。若原批次能复现而单张结果变了，就把批次设置和种子一起留给接手的人。</p>

<p lang="en">The authors tested six text-to-image models across four precision or quantization settings and three GPU types. All reported replay controls matched bit for bit. To reproduce a selected image, first rerun the original batch on the original GPU with the same settings, then generate the target image on its own. If the batch reproduces the image and the solo run changes it, pass along the batch settings with the seed.</p>
