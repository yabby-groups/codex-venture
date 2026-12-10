---
category: "open-source"
summaryEn: "Character Studio splits reusable character references and one-off scenes into two commands. The maintainers’ small Codex test offers a reason to compare each new pose with the approved design."
summaryZh: "Character Studio 用两个命令分开整理角色参考和制作单张场景。维护者的小样测试里仍有一张图改了身体比例，换姿势后值得对照定稿复核。"
tags: ["character-studio", "character-design", "image-generation"]
titleEn: "Character Studio gives recurring PS2-style characters a reusable reference set"
titleZh: "让 PS2 风格角色反复出场，Character Studio 先做一套参考图"
type: "open-source"
version: "Repository documentation as of December 2026"
verified: "2026-12-10"
status: "current"
tested: false
project: "4992a22e25f5d9a854daf33882f7298683f5671c95db0159a14aa3bb3d57fe00"
editorial: {"score": 74, "tier": "standard", "audience": "core"}
published: "2026-12-10T08:12:49+08:00"
sources: [{"title": "LemonMantis5571/character-studio", "url": "https://github.com/LemonMantis5571/character-studio"}]
---
<p lang="zh-CN">让同一个 PS2 风格的角色出现在几幕分镜里，可以先定下脸、体型、转面和头部参考。12 月 4 日的项目记录显示，采用 MIT 许可证的 Character Studio 把这套工作拆成两个命令。用 <code>/character-references</code> 整理可反复使用的角色参考，用 <code>/character-render</code> 制作单张插画、做风格转换或画具体场景。参考集定稿后，可以留给下一幕用，也可以交给接手的创作者。<a href="https://github.com/LemonMantis5571/character-studio">项目仓库</a></p>

<p lang="en">If a PS2-style character needs to appear in several scenes, settle on face, body, turnaround, and head references first. The December 4 project record for Character Studio, an MIT-licensed repository, shows two commands for the job. Use <code>/character-references</code> to assemble a reusable reference set and <code>/character-render</code> for individual illustrations, style transfers, or scenes. Once approved, the set can carry over to the next scene or go to another artist. <a href="https://github.com/LemonMantis5571/character-studio">Project repository</a></p>

<p lang="zh-CN">换姿势后，把新图和定稿参考并排看，重点核对脸、身体比例和手部。项目维护者用 Codex 内置的 OpenAI 生图工具测试时，有一张场景图改变了角色的身体比例。这组小样复用了测试素材，对新图或新姿势能有多稳定仍待验证。仓库提供的是生成指令和提示词工具，Claude 端实际出图需要另配生图工具。项目文档记录的视觉测试范围是 Codex，本篇依据文档整理。</p>

<p lang="en">After a pose change, compare the new image with the approved references and check the face, body proportions, and hands. The maintainers report that one scene image changed the character’s proportions in their tests with Codex’s built-in OpenAI image generator. The small batch reused test material, so reliability on fresh images and poses remains an open question. The repository supplies instructions and prompt tools. Generating images in Claude requires a separately configured image tool. The repository documents visual tests in Codex, and this write-up is based on the project documentation.</p>
