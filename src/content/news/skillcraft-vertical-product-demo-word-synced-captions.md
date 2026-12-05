---
category: "open-source"
summaryEn: "Four sample videos show how skillcraft pairs screenshots and narration in a vertical demo. You write scenes in JavaScript, and Microsoft’s speech service receives the script."
summaryZh: "skillcraft 用四支样片展示怎样把截图、旁白和逐字字幕做成竖屏讲解。场景用 JavaScript 编排，配音脚本会发往微软语音服务。"
tags: ["skillcraft", "short-form-video", "captions"]
titleEn: "skillcraft makes vertical product demos with word-synced captions"
titleZh: "skillcraft 把产品截图和旁白做成带逐字字幕的竖屏短片"
type: "open-source"
version: "Repository documentation checked December 5, 2026"
verified: "2026-12-05"
status: "current"
tested: false
project: "121d689e13990261c1f0e3297bb178a22a59ec3e6398494729ca303790dc609d"
editorial: {"score": 82, "tier": "standard", "audience": "core"}
published: "2026-12-05T16:00:22+08:00"
sources: [{"title": "aiskills-dev/skillcraft", "url": "https://github.com/aiskills-dev/skillcraft"}]
---
<p lang="zh-CN">打开 skillcraft 仓库里的 rewindcraft 样片，可以看到维护者用 15 句旁白和项目截图讲解一个 GitHub 提交图工具，成片 40 秒。README 还列出另外三支样片，四支合计覆盖 40 至 53 秒。按项目文档，skillcraft 接收脚本和场景块，输出带旁白、逐字同步字幕和进度条的 9:16 MP4。</p>

<p lang="en">The skillcraft repository’s rewindcraft sample uses 15 sentences and project screenshots to explain a GitHub commit-graph tool in 40 seconds. The README links three more examples, with runtimes across the four ranging from 40 to 53 seconds. According to the project documentation, skillcraft takes a script and scene blocks and renders a 9:16 MP4 with narration, word-synced captions, and a progress bar.</p>

<p lang="zh-CN">如果手边已有发布稿和产品截图，可以先看样片里一句旁白对应多少画面，再判断自己愿不愿意用 JavaScript 编排场景。仓库说明目前没有可视化场景编辑器，工具依赖 Python、Chrome 和 ffmpeg，配音所用的 edge-tts 会将脚本文字发送给微软语音服务。项目采用 MIT 许可。本篇依据项目文档和样片清单，未运行生成流程。<a href="https://github.com/aiskills-dev/skillcraft">skillcraft 仓库与样片</a></p>

<p lang="en">If you already have release copy and screenshots, use a sample to see how much appears on screen during a sentence of narration, then decide whether building scenes in JavaScript fits your workflow. The README lists Python, Chrome, and ffmpeg as dependencies and says there is no visual scene editor. For narration, edge-tts sends the script text to Microsoft’s speech service. The project uses the MIT license. This write-up covers the documentation and sample listings. We did not run the generator. <a href="https://github.com/aiskills-dev/skillcraft">skillcraft repository and samples</a></p>
