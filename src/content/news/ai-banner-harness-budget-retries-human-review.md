---
category: "open-source"
summaryEn: "DynaPictures reports a six-size banner run that stopped with one size awaiting a person. Its example also shows why a mock proofreader is not a pixel check."
summaryZh: "DynaPictures 记录了一次六尺寸横幅生成：五张通过，一张交给人工。示例也说明模拟校对不等于检查图片像素。"
tags: ["image-generation", "workflows", "open-source"]
titleEn: "Nine attempts, one banner left for a person"
titleZh: "九次生成后，仍有一张广告横幅留给人工处理"
editorial: {"score": 72, "tier": "standard", "audience": "core"}
published: "2026-12-25T04:00:16+08:00"
sources: [{"title": "dynapictures/ai-banner-harness", "url": "https://github.com/dynapictures/ai-banner-harness"}]
---
<p lang="zh-CN">一套六种尺寸的广告横幅，生成了九次，仍有一张需要人工接手。DynaPictures 在开源示例 <a href="https://github.com/dynapictures/ai-banner-harness">AI banner harness</a> 的 README 中记录了这次运行：模型费用为 0.73 美元，五种尺寸通过检查，160×600 的版本留待人工处理。这是项目方报告的单次结果。</p>

<p lang="en">A set of banners in six sizes took nine attempts, and one still needed a person. In the README for <a href="https://github.com/dynapictures/ai-banner-harness">AI banner harness</a>, DynaPictures reports $0.73 in model fees for that run: five sizes passed its checks, while the 160×600 version was left for manual attention. Those figures describe one run reported by the project.</p>

<p lang="zh-CN">这个示例把需求记录、提示词编写、逐张检查、重试和预算停止条件放在同一个流程里。它也提醒使用者区分演示与真正的视觉校验：项目的模拟校对器读取的是模拟绘图器留下的记录，而不是图片像素，不能据此证明图片内容正确。项目方将其定位为可阅读和修改的小示例，并提供无需 API 密钥的演示；上述运行并非本站实测。</p>

<p lang="en">The example puts the brief, prompt writing, checks, retries and a budget stop in one workflow. Its mock proofreader also illustrates an important limit: it reads records left by the mock painter, not image pixels, so it cannot establish that the image content is correct. The team describes the repository as a small example to read and modify and offers a demo that needs no API keys; we did not run the reported workflow.</p>
