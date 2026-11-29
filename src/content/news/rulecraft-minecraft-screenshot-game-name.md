---
category: "models"
summaryEn: "In the RuleCraft preprint, naming Minecraft improved accuracy across six models on questions where game rules diverged from reality. The result gives vision evaluations a reason to keep a screenshot-only control."
summaryZh: "RuleCraft 预印本发现，在游戏规则偏离现实的题目上，注明《Minecraft》能提高六款模型的准确率。做视觉评测时，保留只给截图的对照组，可以看出明确语境本身带来了多少提升。"
tags: ["rulecraft", "minecraft", "multimodal-models", "evaluation"]
titleEn: "The same Minecraft screenshot gets more accurate answers when you name the game"
titleZh: "同一张《Minecraft》截图，写上游戏名，模型答得更准"
editorial: {"score": 87, "tier": "featured", "audience": "core"}
published: "2026-11-29T14:46:28+08:00"
sources: [{"title": "Multimodal LLMs Know the Game but Assume the Real World", "url": "https://arxiv.org/abs/2611.28745"}]
---
<p lang="zh-CN">同一张《Minecraft》截图，加上游戏名，模型就更容易按游戏里的规则预测结果。RuleCraft 预印本作者报告，在游戏规则与现实不同的题目上，六款受测模型的准确率在主测试集上分别提高了 8.2 至 19.8 个百分点，在高难压力集上提高了 33.8 至 52.7 个百分点。只给截图时，即使模型认得游戏，答错时也往往选中符合现实物理的结果。</p>

<p lang="en">On the same Minecraft screenshot, naming the game made models more likely to predict what would happen under its rules. The RuleCraft preprint reports that, on questions where game rules diverged from reality, accuracy across the six tested models rose by 8.2 to 19.8 percentage points on the main set and by 33.8 to 52.7 points on the harder stress test. With just the screenshot, models often chose the real-world outcome when they got a question wrong, even when they recognized the game.</p>

<p lang="zh-CN">作者用游戏引擎核验了 1,240 道图像题的结果，覆盖 155 条规则，并比较了纯文字、注明游戏名的截图和只给截图三种问法。不提供游戏名时，提醒模型「按画面中这个世界的规则回答」也能缩小相当一部分差距。拿截图问游戏机制时，可以直接给出游戏名。做视觉评测时，则可以保留只给截图的一组，看看模型在没有提示时会选哪套规则。<a href="https://arxiv.org/abs/2611.28745">RuleCraft 预印本</a></p>

<p lang="en">The authors checked the outcomes of 1,240 image questions covering 155 rules in the game engine. They compared text-only prompts, screenshots with the game named, and screenshots alone. Even without naming the game, asking models to answer using the rules of the world shown closed much of the gap. If you’re asking about a game mechanic from a screenshot, include the game’s name. If you’re evaluating a vision model, keep a screenshot-only condition to see which rules it chooses without a cue. <a href="https://arxiv.org/abs/2611.28745">RuleCraft preprint</a></p>
