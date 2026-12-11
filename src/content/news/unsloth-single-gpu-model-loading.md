---
category: "open-source"
summaryEn: "Unsloth v0.1.932-beta keeps a model on a single GPU when it fits, even on a multi-GPU PC. Check the build and per-card memory use when a second card looks idle."
summaryZh: "Unsloth v0.1.932-beta 改了多显卡 PC 的加载行为。第二张卡空着时，先看当前版本，再确认模型能否装进单卡显存。"
tags: ["unsloth", "local-inference", "gpu"]
titleEn: "Why Unsloth’s new beta can leave your second GPU idle"
titleZh: "Unsloth 新版 beta 为何会让第二张显卡闲着"
editorial: {"score": 74, "tier": "standard", "audience": "core"}
published: "2026-12-11T12:00:17+08:00"
sources: [{"title": "More Qwen4 Optims", "url": "https://github.com/unslothai/unsloth/releases/tag/v0.1.932-beta"}]
---
<p lang="zh-CN">在装有两张或更多 GPU 的 PC 上，只要模型能装进一张卡，Unsloth v0.1.932-beta 就会把它加载到一张卡上。danielhanchen 于 2026 年 12 月 10 日发布的版本说明称，这种加载方式比分摊到多张卡更快。<a href="https://github.com/unslothai/unsloth/releases/tag/v0.1.932-beta">Unsloth 发布说明</a></p>

<p lang="en">On a PC with two or more GPUs, Unsloth v0.1.932-beta loads a model onto one card if it fits there. In the December 10, 2026 release notes, danielhanchen says this is faster than splitting the model across cards. <a href="https://github.com/unslothai/unsloth/releases/tag/v0.1.932-beta">Unsloth release notes</a></p>

<p lang="zh-CN">升级后如果另一张卡看起来空着，先核对正在运行的版本，再确认当前模型能否装进一张卡，并查看各卡显存占用。如果确实能装下，模型只占用一张卡的显存符合这版的加载规则。</p>

<p lang="en">If the second card looks idle after the upgrade, check which build is running, whether your model fits on one card, and how much memory each card is using. If the model fits, seeing it occupy memory on just one card is expected in this beta.</p>
