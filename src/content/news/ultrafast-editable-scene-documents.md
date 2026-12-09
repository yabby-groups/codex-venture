---
category: "video"
summaryEn: "A vertical pottery-class teaser shows how ultrafast pairs a finished clip with editable source, a useful pattern for titles and camera effects you expect to revise."
summaryZh: "ultrafast 把一条竖屏陶艺课预告和它的场景文档片段放在一起，展示了反复改标题和镜头效果的片头可以怎样保留源文件。"
tags: ["programmatic-video", "motion-design", "gpu"]
titleEn: "ultrafast puts a vertical teaser in an editable scene document"
titleZh: "预告片标题又改了？ultrafast 把片头写进场景文档"
editorial: {"score": 71, "tier": "standard", "audience": "core"}
published: "2026-12-09T18:00:44+08:00"
sources: [{"title": "ultrafastmov/ultrafast", "url": "https://github.com/ultrafastmov/ultrafast"}]
---
<p lang="zh-CN">ultrafast 的 README 把一条 1080 × 1920 的陶艺课预告和生成它的场景文档片段摆在一起。项目的做法是让编码代理编写动效文字、3D 场景和镜头效果，再交给 GPU 渲染。活动标题一改再改时，可以把那份场景文档当成片头模板的源文件，每次改完再导出。<a href="https://github.com/ultrafastmov/ultrafast">项目与样片</a></p>

<p lang="en">The ultrafast README shows a 1080 × 1920 pottery-class teaser alongside an excerpt of the scene document that produced it. The project has a coding agent write animated text, 3D scenes, and camera effects for the GPU to render. For an event title that keeps changing, the scene document gives you a source file to edit and render again.</p>

<p lang="zh-CN">README 的快速安装入口标注了 Apple 芯片版 macOS 和 Linux x86_64。仓库展示的是样片和文档片段，本次未运行渲染，也未验证替换标题时能否只重渲染受影响的镜头。评估返工成本时，先按整条重新导出估算。<a href="https://github.com/ultrafastmov/ultrafast">项目 README</a></p>

<p lang="en">The README lists macOS on Apple silicon and Linux x86_64 for its quick install route. The repository shows a finished clip and a scene excerpt. We did not run the renderer or verify whether a title edit can rerender only the affected shot. Budget for a full export when estimating the cost of revisions. <a href="https://github.com/ultrafastmov/ultrafast">Project README</a></p>
