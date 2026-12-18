---
category: "models"
summaryEn: "A model card reports 99.51% test accuracy while warning that its classifier may recognize writing style rather than verify claims."
summaryZh: "模型卡报告 99.51% 的测试准确率，同时提醒分类器可能识别的是文风，并不会核查事实。"
tags: ["bert", "text-classification", "evaluation"]
titleEn: "A fake-news classifier scores 99.51%—but may be learning writing style"
titleZh: "假新闻模型准确率达 99.51%，作者却提醒它可能只学会了文风"
editorial: {"score": 74, "tier": "standard", "audience": "core"}
published: "2026-12-18T08:01:00+08:00"
sources: [{"title": "himanshu-57/fake-news-bert", "url": "https://huggingface.co/himanshu-57/fake-news-bert"}]
---
<p lang="zh-CN">一个假新闻分类模型的模型卡报告，在 5,115 篇留出测试文章上，准确率和 F1 均为 99.51%。但作者同时提醒：数据集里的真假文章文风差异很大，模型可能学到的是专业报道的写作风格，而不是判断说法是否属实。</p>

<p lang="en">The model card for a fake-news classifier reports 99.51% accuracy and F1 on a held-out set of 5,115 articles. Its author also cautions that real and fake articles in the dataset differ substantially in writing style, so the model may have learned the style of professional reporting rather than whether claims are true.</p>

<p lang="zh-CN">这款基于 BERT 的英文分类模型只读取前 256 个 token，也不查询外部来源核对事实。作者预计，它在其他媒体、话题或年份的文章上准确率可能更低。这个例子提醒使用者：测试分数需要结合数据差异、输入截断和是否具备外部事实核查能力来理解；所列结果是作者报告，并非独立测试。</p>

<p lang="en">The English-language BERT classifier reads only the first 256 tokens and does not check claims against external sources. Its author expects accuracy to be lower on articles from other outlets, topics or years. The example makes three details worth checking alongside a test score: differences in the dataset, what input gets truncated, and whether the system checks external facts. The results are reported by the author, not independently tested.</p>
