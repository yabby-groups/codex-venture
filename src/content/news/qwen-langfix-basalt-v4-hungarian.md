---
category: "models"
summaryEn: "A report of missing Hungarian accents prompted v4 to expand its language probe and ease off when the probe is uncertain. Thai remained the weakest case in the port’s tests."
summaryZh: "匈牙利语重音符号丢失的报告促成了 v4 更新。新版扩充语言探针，在判断不确定时减弱修正，仓库自测中泰语仍是改善最少的一组。"
tags: ["qwen", "basalt", "multilingual"]
titleEn: "Qwen’s language-mixing fix eases off when it’s unsure"
titleZh: "Qwen 串语补丁 v4 在认不准语言时减弱修正"
editorial: {"score": 78, "tier": "standard", "audience": "core"}
published: "2026-12-08T00:00:41+08:00"
sources: [{"title": "yi-sudo/qwen4-langfix-basalt", "url": "https://github.com/yi-sudo/qwen4-langfix-basalt"}]
---
<p lang="zh-CN">据 yi-sudo 的移植仓库 README，用户 k3dani 发现，打开 Qwen4-35B-A3B 的串语修正后，匈牙利语更容易丢失重音符号。当时用于识别语言的探针覆盖 24 种语言，没有匈牙利语。12 月 7 日更新的 v4 加入了匈牙利语、捷克语、斯洛伐克语、罗马尼亚语、芬兰语和克罗地亚语。探针对语言判断越不确定，修正就越轻。</p>

<p lang="en">According to yi-sudo’s port README, user k3dani found that enabling the language-mixing correction for Qwen4-35B-A3B made Hungarian answers more likely to lose their accents. The language probe covered 24 languages at the time, with Hungarian outside that set. The December 7 v4 update adds Hungarian, Czech, Slovak, Romanian, Finnish and Croatian. It also applies a lighter correction when the probe is unsure of the language.</p>

<p lang="zh-CN">这次移植面向 Basalt v0.7.0 的 Qwen4 引擎，沿用 SGLang 版本拟合好的修正文件，只转换了文件格式。仓库自测中，泰语仍是改善最少的一组，30 条回答里还有 16 至 17 条串入其他语言。试用时可以用同一批目标语言提示词各跑一次开关对照，分别记录串语和重音或字形错误。两类错误可能朝不同方向变化。<a href="https://github.com/yi-sudo/qwen4-langfix-basalt">移植仓库</a></p>

<p lang="en">The port targets the Qwen4 engine in Basalt v0.7.0. It uses the correction fitted for SGLang, converted to a format Basalt can read. Thai improved least in the repository’s tests, with language mixing still present in 16 to 17 of 30 answers. If you try the patch, run the same target-language prompts with it on and off. Track language mixing separately from accent or script errors, since the two can move in different directions. <a href="https://github.com/yi-sudo/qwen4-langfix-basalt">Port repository</a></p>
