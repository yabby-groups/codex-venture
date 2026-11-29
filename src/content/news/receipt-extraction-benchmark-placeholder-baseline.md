---
category: "coding"
summaryEn: "Gabby Gill reports that a fine-tuned Gemma 3 270M matched a larger model on six fictional receipts in about a second per receipt. Before fine-tuning, the small model earned 11 points by copying the example, a failure worth checking for in your own scorer."
summaryZh: "据 Gabby Gill 自述，微调后的小模型在 6 张虚构收据上追平大模型，每张文本约耗时 1 秒。微调前照抄示例也能拿到 11 分，这给自建评分器提供了一个可直接复用的检查。"
tags: ["gemma", "structured-extraction", "evaluation", "cpu"]
titleEn: "Before swapping receipt models, see what your scorer gives away"
titleZh: "给收据抽取换小模型前，先测测评分器会白送几分"
type: "comparisons"
version: "Gemma 3 270M / Gemma 4 E4B, six-receipt text benchmark, source checked 2026-11-29"
verified: "2026-11-30"
status: "current"
tested: false
editorial: {"score": 88, "tier": "featured", "audience": "core"}
published: "2026-11-30T00:01:41+08:00"
sources: [{"title": "I fine-tuned a 270M model to read receipts as well as a 3 GB one (free Colab GPU, fictional data, C# test)", "url": "https://dev.to/gabby_gill_23c85a86800564/i-fine-tuned-a-270m-model-to-read-receipts-as-well-as-a-3-gb-one-free-colab-gpu-fictional-data-3f"}]
---
<p lang="zh-CN">Gabby Gill 在 ReceiptBench 里发现，未经微调的 Gemma 3 270M 把提示词里的 JSON 示例原样抄回，仍然拿到了 11 分。测试只有 6 张虚构收据，每张核对 7 个字段。示例里的零恰好与部分正确值相同，逐字段总分于是把碰巧命中也算进了抽取成绩。<a href="https://dev.to/gabby_gill_23c85a86800564/i-fine-tuned-a-270m-model-to-read-receipts-as-well-as-a-3-gb-one-free-colab-gpu-fictional-data-3f">Gill 的原始记录</a>。</p>

<p lang="en">In Gabby Gill’s ReceiptBench, the untuned Gemma 3 270M copied the JSON example from the prompt verbatim and still scored 11 points. The benchmark checked seven fields on each of six fictional receipts. Some of the example’s zeros matched the expected values, so the field-level score gave the model credit for those accidental hits. <a href="https://dev.to/gabby_gill_23c85a86800564/i-fine-tuned-a-270m-model-to-read-receipts-as-well-as-a-3-gb-one-free-colab-gpu-fictional-data-3f">Gill’s original write-up</a>.</p>

<p lang="zh-CN">为自己的抽取任务做小测时，可以先固定输入文本和预期答案，按字段定义比较规则，例如金额精确到分、日期统一格式。把提示词里的示例直接交给评分器跑一遍，看看哪些字段会白拿分。零可能是合法税额，可以保留真实的零值用例，同时加入对应的非零用例，并把整张单据全对的数量和逐字段得分一起记录。</p>

<p lang="en">For your own extraction benchmark, fix the input texts and expected answers, then define how each field is checked, such as comparing amounts to the cent and using a consistent date format. Feed the prompt’s example directly into the scorer to see where it earns points for free. Zero can be a valid tax amount, so keep legitimate zero-value cases, add corresponding nonzero cases, and track how many receipts are entirely correct alongside the field-level score.</p>

<p lang="zh-CN">用同一批文本、提示词和计时口径比较微调前后与大模型基线。Gill 报告，微调后的 Gemma 3 270M 约占 0.3 GB，在笔记本 CPU 上每张约 1 秒，42 个字段全对。约 3 GB 的 Gemma 4 E4B 同样是 42 个字段全对，每张约 31 秒。这组耗时从收据文本开始。若产品接收照片，再单独测量包含图像转文字的全流程，并用未参与训练、版式更多的样本复核换模型的决定。本文依据作者在 2026 年 11 月 28 日发布的记录，结果限于这 6 张虚构收据。</p>

<p lang="en">Use the same texts, prompt, and timing boundaries to compare the untuned model, the fine-tuned model, and the larger baseline. Gill reports that the fine-tuned Gemma 3 270M took up about 0.3 GB and got all 42 fields right in about one second per receipt on a laptop CPU. The roughly 3 GB Gemma 4 E4B also got all 42 fields right and took about 31 seconds per receipt. That timing starts with receipt text. If your product accepts photos, time the full path including image-to-text conversion, and check the model swap on held-out samples with a wider range of layouts. This comparison draws on Gill’s November 28, 2026 write-up and covers six fictional receipts.</p>
