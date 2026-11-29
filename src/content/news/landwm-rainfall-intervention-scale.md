---
category: "models"
summaryEn: "LandWM’s water-conserving version captured a local wetting response but reacted too weakly to region-wide rain. The result gives hydrology teams a reason to test scenarios at both scales."
summaryZh: "LandWM 的水量守恒版本能让单个网格呈现与探针观测相符的湿润响应，但全区加雨时响应偏弱。做水文情景推演时，值得分别测试这两种尺度。"
tags: ["hydrology", "world-models"]
titleEn: "LandWM responded to a local storm but underreacted to region-wide rain"
titleZh: "LandWM 能跟上单网格加雨，全区加雨时响应却偏弱"
editorial: {"score": 71, "tier": "standard", "audience": "vertical"}
published: "2026-11-29T19:31:46+08:00"
sources: [{"title": "Learning Land-Surface Hydrology World Model from Satellite Observations", "url": "https://arxiv.org/abs/2611.28963"}]
---
<p lang="zh-CN">给美国南部大平原的一个网格加一场模拟降雨，LandWM 里遵循水量守恒的版本给出了土壤变湿的响应，与作者在探针上看到的自然降雨响应相符。换成通用循环状态转移后，模型仍保有预测表现，对单网格加雨却几乎没有反应。作者把同样的降雨铺到全区时，两种版本的相对表现反转，守恒版的响应偏弱。</p>

<p lang="en">When the LandWM authors added a simulated storm to one grid cell in the U.S. Southern Great Plains, the version governed by water conservation produced a wetting response consistent with what the authors saw in probe readings after natural storms. Replacing that transition with a generic recurrent one preserved forecast performance, but the model barely responded to the single-cell storm. When the researchers applied the same rainfall across the region, the relative results reversed and the conserving version responded too weakly.</p>

<p lang="zh-CN">这篇预印本描述的是一项区域水文实验。对准备把预测模型用于情景推演的团队，可以把局部降雨和区域降雨都纳入评审，在常规预测分数旁单列两种情景的响应方向和幅度。这样就能看出，一个版本在哪个尺度上跟得上输入变化。<a href="https://arxiv.org/abs/2611.28963">LandWM 预印本</a></p>

<p lang="en">The preprint describes a regional hydrology experiment. Teams evaluating a forecast model for scenario analysis can test both local and region-wide rainfall changes, then report the direction and size of each response alongside ordinary forecast scores. That makes it possible to see at which scales each version responds appropriately. <a href="https://arxiv.org/abs/2611.28963">LandWM preprint</a></p>
