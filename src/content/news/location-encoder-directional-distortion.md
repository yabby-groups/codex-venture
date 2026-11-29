---
category: "models"
summaryEn: "A study of 13 checkpoints uses equal-distance samples in 32 directions to reveal local distortion in geographic embeddings without inspecting model internals."
summaryZh: "研究者用 32 个方向的等距采样检查了 13 个模型检查点，只看输出就能找出地理嵌入的局部畸变。"
tags: ["geospatial-ai", "embeddings", "retrieval"]
titleEn: "Equally distant places can look closer or farther in a location embedding"
titleZh: "同样远的两个地点，位置编码器可能觉得一个更近"
editorial: {"score": 80, "tier": "standard", "audience": "adjacent"}
published: "2026-11-29T15:45:31+08:00"
sources: [{"title": "Tissot indicatrix for location encoders: Characterizing local distortion in learned geographic embeddings", "url": "https://arxiv.org/abs/2611.29249"}]
---
<p lang="zh-CN">从同一个地点沿两个方向走同样远，位置编码器给出的向量变化可能不同。论文作者借用地图制图中的蒂索变形示意法，从同一地点沿 32 个方向取等距样点，仅用编码器输出拟合一个椭圆，以椭圆的长短轴比例和朝向描述局部畸变。<a href="https://arxiv.org/abs/2611.29249">论文摘要</a></p>

<p lang="en">Move the same distance in two directions from one location and a location encoder can register different changes in its embeddings. The authors adapt a cartographic method called Tissot’s indicatrix. They sample points at the same distance in 32 directions and use only the encoder outputs to fit an ellipse. Its elongation and orientation describe local distortion. <a href="https://arxiv.org/abs/2611.29249">Paper abstract</a></p>

<p lang="zh-CN">作者检查了五个编码器家族的 13 个检查点，发现畸变随地点而变。GeoCLIP 的方向性畸变指标与其 Equal Earth 输入几何的对应指标相关系数为 0.88，其他被测编码器的相关性较弱或中等。如果附近搜索有硬性的地理半径要求，可以在业务区域做一轮等距取样，并用实际地理距离给返回结果加一道过滤。</p>

<p lang="en">Across 13 checkpoints from five encoder families, the authors found that distortion varied by location. GeoCLIP’s anisotropy measure correlated at 0.88 with the corresponding measure for its Equal Earth input geometry. The other encoders tested showed weak to moderate correlations. If your nearby search has a strict geographic radius, sample at equal distances in the areas you serve and filter the returned results by actual geographic distance.</p>
