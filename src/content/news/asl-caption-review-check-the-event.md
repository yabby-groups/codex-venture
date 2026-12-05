---
category: "video"
summaryEn: "A 271-clip exploratory comparison gives caption teams a review pattern. Score the same clip IDs, then inspect who did what and how it turned out."
summaryZh: "一项覆盖 271 段片段的探索评测提供了一个可复用的办法。先在相同片段上比较分数，再人工检查人物、动作和结果。"
tags: ["asl", "accessibility", "evaluation", "captions"]
titleEn: "The ASL caption got Bob Dylan’s name right and the event wrong"
titleZh: "手语字幕认出了鲍勃·迪伦，却说错了整件事"
type: "workflows"
version: "271-clip exploratory FLEURS-ASL subset reported on 2026-12-04"
verified: "2026-12-05"
status: "current"
tested: false
editorial: {"score": 83, "tier": "standard", "audience": "adjacent"}
published: "2026-12-05T12:04:39+08:00"
sources: [{"title": "Gemini 4 Neon improved our ASL text scores. The short clips still lost.", "url": "https://dev.to/jianqiang_wang_06b88ac60c/gemini-4-neon-improved-our-asl-text-scores-the-short-clips-still-lost-3203"}]
---
<p lang="zh-CN">字幕里出现了「诺贝尔奖」「鲍勃·迪伦」和「瑞典学院」，整件事却讲错了。在 Jianqiang Wang 发表的一次美式手语（ASL）到英语探索评测中，原意是未能联系上获奖者，模型输出却写成了委员会内部风波。文本匹配分数可以给正确出现的词加分，评审时还得看这些词组成了什么事件。<a href="https://dev.to/jianqiang_wang_06b88ac60c/gemini-4-neon-improved-our-asl-text-scores-the-short-clips-still-lost-3203">Jianqiang Wang 的评测记录</a></p>

<p lang="en">The caption recovered “Nobel,” “Bob Dylan,” and “Swedish Academy,” then got the event wrong. In an exploratory American Sign Language (ASL) to English evaluation published by Jianqiang Wang, a failed attempt to contact the winner became a story about committee turmoil. A text-match score can reward the words the model recovered. Reviewers still need to check the event those words describe. <a href="https://dev.to/jianqiang_wang_06b88ac60c/gemini-4-neon-improved-our-asl-text-scores-the-short-clips-still-lost-3203">Jianqiang Wang’s evaluation write-up</a></p>

<p lang="zh-CN">比较模型时，先按片段 ID 取交集，再在同一批片段上计分。Wang 的团队在相同的 271 段上比较五组输出，其中 Uni-Sign 三组使用已锁定的历史预测。作者报告，原生视频输入以每秒 8 帧评测的那组，衡量字幕与参考译文字符重合程度的 chrF 为 24.30，三组 Uni-Sign 为 20.59 到 21.45。预算用完时，原队列的 523 段里还有 252 段未尝试，因此这些数字只覆盖已完成的子集。</p>

<p lang="en">For a model comparison, match outputs by clip ID and score the shared set. Wang’s team compared five sets of outputs on the same 271 clips, using locked historical predictions for the three Uni-Sign configurations. The author reported a chrF score of 24.30 for the model evaluated on native video at 8 frames per second, compared with 20.59 to 21.45 for the Uni-Sign configurations. ChrF measures character overlap with a reference translation. When the evaluation reached its budget limit, 252 of the 523 queued clips had yet to be attempted, so the scores cover the completed subset.</p>

<p lang="zh-CN">在同一批片段里抽几条短片，请能读懂 ASL 的评审对照视频和译文，分别记下谁做了什么、结果如何。遇到专名都对、事件却错的字幕，保留片段 ID 和这两处表述，方便团队在评审会上回看原片。把这种语义错误和文本分数一起呈现。</p>

<p lang="en">Sample short clips from that same set and have an ASL-fluent reviewer check the video against the translation. Record who did what and how it turned out. When a caption gets the names right but changes the event, keep the clip ID and both readings so the team can revisit the video during review. Report these meaning errors alongside the text scores.</p>
