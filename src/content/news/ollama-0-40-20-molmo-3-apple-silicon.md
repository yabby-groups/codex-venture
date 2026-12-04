---
category: "models"
summaryEn: "Ollama v0.40.20 adds Ai2’s Molmo 3 on Apple silicon. A screenshot with similar buttons gives you a quick way to try its image-pointing capability."
summaryZh: "Ollama v0.40.20 在 Apple 芯片 Mac 上支持 Ai2 的 Molmo 3。找一张带有相似按钮的截图，就可以试试它能否指出指定控件。"
tags: ["ollama", "molmo-3", "apple-silicon", "vision-language-models"]
titleEn: "Ollama brings Molmo 3 image pointing to Apple silicon Macs"
titleZh: "Ollama 加入 Molmo 3，Apple 芯片 Mac 可以试图像指点"
blocks: [{"code": "ollama run molmo3", "file": "", "kind": "code", "language": "bash", "title": {"en": "Launch Molmo 3 with Ollama v0.40.20", "zh": "用 Ollama v0.40.20 启动 Molmo 3"}}]
editorial: {"score": 65, "tier": "standard", "audience": "core"}
published: "2026-12-05T02:00:18+08:00"
sources: [{"title": "v0.40.20", "url": "https://github.com/ollama/ollama/releases/tag/v0.40.20"}]
---
<p lang="zh-CN">Ollama 在 11 月 28 日发布的 v0.40.20 中加入了 Ai2 的 Molmo 3。这一版仅在搭载 Apple 芯片的 Mac 上支持 Molmo 3，其他平台的支持仍待后续更新。发布说明列出了 4B 和 8B 两种模型，并确认支持图像指点和分割，也就是指出目标的位置、划出目标所在的区域。<a href="https://github.com/ollama/ollama/releases/tag/v0.40.20">Ollama 发布说明</a></p>

<p lang="en">Ollama added Ai2’s Molmo 3 in v0.40.20 on November 28. This release supports Molmo 3 only on Apple silicon Macs, with support for other platforms still to come. The release notes list 4B and 8B models and support for pointing and segmentation, which let the model indicate an object’s location or mark the area it occupies. <a href="https://github.com/ollama/ollama/releases/tag/v0.40.20">Ollama release notes</a></p>

<p lang="zh-CN">启动后，可以用一张有多个相似控件的截图试试，问「请指出搜索框右侧的筛选按钮」，再对照原图看它是否指对了。给目标加上相对位置，比直接问「图里有什么」更容易看出模型能不能区分相邻的控件。</p>

<p lang="en">Once the model starts, try a screenshot with several similar controls. Ask it to point to the filter button to the right of the search box, then check its answer against the image. Giving the target a position relative to another control makes it easier to see whether the model can distinguish nearby buttons.</p>
