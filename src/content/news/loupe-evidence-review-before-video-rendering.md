---
category: "video"
summaryEn: "Loupe scores evidence gathering and planning before a video is rendered. Its criteria also work as a storyboard review for factual videos."
summaryZh: "Loupe 把证据检索和规划放在渲染前评分。创作者也可以用它检查分镜里的事实、画面和事件顺序。"
tags: ["video-generation", "visual-references", "storyboarding"]
titleEn: "Loupe checks facts, visuals, and timing before rendering AI video"
titleZh: "Loupe 在 AI 视频渲染前核对事实、画面和顺序"
blocks: [{"kind": "notice", "text": {"en": "For each shot, write down what the viewer should see, which fact needs verification, which reference image supports it and where that image came from, and where the shot belongs in the sequence.", "zh": "逐镜头写下观众应该看到什么、哪项事实需要核对、哪张参考图能提供依据及其出处，以及这个镜头应排在什么位置。"}, "title": {"en": "A pre-render review for each shot", "zh": "渲染前逐镜头核对"}}]
editorial: {"score": 82, "tier": "standard", "audience": "core"}
published: "2026-11-29T06:16:09+08:00"
sources: [{"title": "Loupe: Reinforcing Knowledge-Intensive Video Generation Agents", "url": "https://arxiv.org/abs/2611.31895"}]
---
<p lang="zh-CN">Loupe 在生成视频之前先查证据。论文作者让代理检索并核对文字和图像，把查到的材料整合成分时段的视频提示词和参考图。训练时，作者按每道题的事实、视觉和时序要求给中间的搜索与规划决策打分，视频渲染前就能给这些步骤提供反馈。</p>

<p lang="en">Loupe checks evidence before generating a video. The paper’s authors have the agent retrieve and verify text and images, then turn that material into prompts for different parts of the clip, with reference images. During training, the authors score intermediate search and planning decisions against each prompt’s factual, visual, and timing requirements, giving those steps feedback before a video is rendered.</p>

<p lang="zh-CN">作者用自建 Search-VBench 的 150 道留出题评估了三个视频生成器，报告 MiniMax-H3 的总分从 32.80 升到 70.67。这是该基准上的结果。做历史或科普短片时，可以借用它的检查时机，把证据核对放到分镜稿阶段，趁提示词和参考图还能直接改的时候处理问题。<a href="https://arxiv.org/abs/2611.31895">arXiv 预印本</a></p>

<p lang="en">The authors evaluated three video generators on 150 held-out prompts from Search-VBench, a benchmark they built. They reported that MiniMax-H3’s overall score rose from 32.80 to 70.67 on that benchmark. The timing of the review is useful for a history or science short. Check the evidence at the storyboard stage, while the prompts and reference images are still easy to change. <a href="https://arxiv.org/abs/2611.31895">arXiv preprint</a></p>
