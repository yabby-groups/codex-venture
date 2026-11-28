---
category: "models"
summaryEn: "MOZAIC tests four versions of each source clip. Its results show how a single accuracy score can hide missed audio-only fakes and weaker performance on an unseen generator."
summaryZh: "MOZAIC 用同一源片段的四种音画真假组合做评测。结果显示，只看总分容易漏掉声音造假的识别短板，以及遇到陌生生成器时的性能下滑。"
tags: ["deepfakes", "multimodal", "evaluation"]
titleEn: "MOZAIC’s top multimodal model got 7.5% of audio-only fakes right"
titleZh: "画面真、声音假，MOZAIC 四分类第一的多模态模型只认对 7.5%"
editorial: {"score": 84, "tier": "standard", "audience": "adjacent"}
published: "2026-11-29T07:45:29+08:00"
sources: [{"title": "MOZAIC: An Audio-Video Deepfake Benchmark for Telling What Is Fake", "url": "https://arxiv.org/abs/2611.31301"}]
---
<p lang="zh-CN">MOZAIC 把同一源片段做成四个版本，让画面和声音各自独立变化：都真、只改画面、只改声音、两者都改。论文作者评测了 12 个音视频多模态大模型，其中四分类任务表现最好的模型总体准确率为 35.6%，对仅画面造假的片段识别率为 43.6%，对仅声音造假的片段则为 7.5%。</p>

<p lang="en">MOZAIC gives each source clip four versions, varying audio and video independently. Both can be genuine, either can be manipulated on its own, or both can be manipulated. The authors evaluated 12 audiovisual multimodal language models. The best model on the four-way task reached 35.6% overall accuracy and correctly identified 43.6% of video-only fakes and 7.5% of audio-only fakes.</p>

<p lang="zh-CN">专门训练的检测器在常规四分类评测中最高达到 98.4%。把一种换脸生成器留到测试时才使用，最佳检测器的得分降至 78.3%。如果要为素材核验选工具，可以要求评测分别列出仅声音造假与仅画面造假的结果，并单独报告训练时未见过的生成器上的表现。</p>

<p lang="en">A trained detector reached 98.4% in the standard four-way evaluation. With a face-swap generator held out of training, the best detector scored 78.3%. When choosing a tool to help verify footage, ask for separate results on audio-only and video-only manipulation, along with scores for generators the detector did not encounter in training.</p>
