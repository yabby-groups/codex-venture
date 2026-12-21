---
category: "open-source"
summaryEn: "Model Mover documents a local workflow for copying 3D assets and their metadata between supported services, with a caveat for Sketchfab models that have downloads disabled."
summaryZh: "Model Mover 提供一条在受支持服务之间复制 3D 资产及元数据的本地路径；Sketchfab 禁止下载的模型需要留意额外选项。"
tags: ["3d", "ai", "backup"]
titleEn: "Model Mover copies AI-generated 3D assets between platforms"
titleZh: "给 AI 生成的 3D 模型搬家，Model Mover 默认保留源文件"
type: "open-source"
version: "README accessed 2026-12-21"
verified: "2026-12-21"
status: "current"
tested: false
project: "06a1b6b9e44abfe385be7927f5bbd568b09b94c1481f2ee46699528fe3a526b3"
editorial: {"score": 68, "tier": "standard", "audience": "core"}
published: "2026-12-21T22:00:47+08:00"
sources: [{"title": "chrispmonkey/modelmover", "url": "https://github.com/chrispmonkey/modelmover"}]
---
<p lang="zh-CN">想把自己有权复制的 AI 生成 3D 模型备份到本地，<a href="https://github.com/chrispmonkey/modelmover">Model Mover</a> 的项目文档给出了一条路径：从 Meshy 等平台复制模型到本地文件夹、云盘或其他受支持的服务。作者称，搬运时会携带名称、描述、标签、许可和集合等信息。</p>

<p lang="en">To back up AI-generated 3D models you have the right to copy, the <a href="https://github.com/chrispmonkey/modelmover">Model Mover</a> documentation describes a route from services such as Meshy to a local folder, cloud drive, or another supported destination. The author says transfers carry information including names, descriptions, tags, licenses, and collections.</p>

<p lang="zh-CN">项目称工具在自己的电脑上运行，可在浏览器中选择模型并查看传输进度。默认操作是复制，不删除或修改源模型；对于关闭下载的 Sketchfab 模型，文档另列了一项测试版选项，可为本次复制临时开启下载后再切回。仓库采用 Apache 2.0 许可证；上述能力来自项目文档，尚未经本站运行验证。</p>

<p lang="en">The project says the tool runs on your computer and lets you select models and follow their transfer in a browser. It copies by default without deleting or changing the source. For Sketchfab models with downloads disabled, the documentation describes a separate beta option that temporarily enables downloading for the copy and then switches it back. The repository uses the Apache 2.0 license; these capabilities are based on the project documentation and have not been run by our editors.</p>
