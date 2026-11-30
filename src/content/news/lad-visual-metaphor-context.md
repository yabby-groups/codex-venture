---
category: "models"
summaryEn: "A training-free method adds a search for context before interpreting a visual metaphor. On S100, GPT-4o-mini gained 30 percentage points in English multiple-choice accuracy and 10 in Chinese."
summaryZh: "LAD 让模型先找背景再解释视觉隐喻，无需重新训练。GPT-4o-mini 在 S100 选择题上的英文准确率提高了 30 个百分点，中文提高了 10 个百分点。"
tags: ["multimodal", "visual-metaphors", "evaluation"]
titleEn: "Context helped GPT-4o-mini read visual metaphors, with a bigger gain in English"
titleZh: "先找背景再读视觉隐喻，GPT-4o-mini 在英文题上提升更大"
editorial: {"score": 80, "tier": "standard", "audience": "core"}
published: "2026-11-30T15:33:46+08:00"
sources: [{"title": "Let Androids Dream: From Visual Elements to Emergent Implications via Contextual Alignment", "url": "https://arxiv.org/abs/2505.17019"}]
---
<p lang="zh-CN">同一个 GPT-4o-mini，先找背景再解释图片，在 S100 视觉隐喻选择题上的英文准确率从 44% 升到 74%，中文从 42% 升到 52%。这是 Chenhao Zhang 和 Yazhe Niu 在 2026 年 11 月 21 日修订的 LAD 预印本 v3 中报告的结果。两种语言分别提高了 30 和 10 个百分点。</p>

<p lang="en">When GPT-4o-mini looked for context before interpreting an image, its multiple-choice accuracy on the S100 visual metaphor benchmark rose from 44% to 74% in English and from 42% to 52% in Chinese. Chenhao Zhang and Yazhe Niu reported those gains of 30 and 10 percentage points in the third version of their LAD preprint, revised on November 21, 2026.</p>

<p lang="zh-CN">LAD 无需重新训练模型。它先梳理画面元素及其关系，再按需从模型已有知识或网页检索中找背景，最后结合画面解释隐喻。用模型解读海报或梗图时，可以借用这个顺序，要求模型指出哪些画面细节支持它的解释，再用自己的中英文素材分别比较直接作答与补充背景后的表现。论文中的增幅来自 S100 的选择题。</p>

<p lang="en">LAD requires no retraining. It maps the visual elements and their relationships, draws on the model’s existing knowledge or web search as needed, and uses that context to interpret the metaphor. For posters or memes, try the same sequence and ask the model which visual details support its reading. Compare direct answers with context-assisted answers on your own English and Chinese examples separately. The reported gains are for S100’s multiple-choice questions.</p>
