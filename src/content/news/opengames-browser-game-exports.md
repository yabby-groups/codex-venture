---
category: "open-source"
summaryEn: "OpenGames documents four export formats for agent-built browser games. Native mobile packaging and app store releases are separate work."
summaryZh: "OpenGames 为编码 Agent 制作的浏览器游戏列出了四种导出方式。原生移动端打包和商店上架需要另行适配。"
tags: ["opengames", "browser-games", "webgl2", "three-js"]
titleEn: "What can OpenGames ship from a browser game prototype?"
titleZh: "用 OpenGames 做小游戏，能交付哪几种浏览器试玩版？"
type: "open-source"
version: "Repository documentation reviewed 2026-12-09"
verified: "2026-12-09"
status: "current"
tested: false
project: "4cf5d54ef86bc4d37947d0ecb0c60572f1197aa25616e13c3d7bc4b669254da4"
editorial: {"score": 64, "tier": "standard", "audience": "core"}
published: "2026-12-09T22:00:55+08:00"
sources: [{"title": "daphne-capital/OpenGames", "url": "https://github.com/daphne-capital/OpenGames"}]
---
<p lang="zh-CN">如果周末项目要交一份浏览器试玩版，OpenGames 的 README 给出了四种交付形态：单文件 HTML、静态站点、PWA 和 ZIP 压缩包。这个采用 MIT 许可证的项目把 WebGL2 的 2D 引擎、基于 Three.js 的 3D 引擎和自动验收工具放进同一套工程，供编码 Agent 构建和检查浏览器游戏。</p>

<p lang="en">If your weekend project ends with a playable browser build, the OpenGames README lists four output formats: a single HTML file, a static site, a progressive web app (PWA), and a ZIP bundle. The MIT-licensed project packages a WebGL2 engine for 2D, a Three.js engine for 3D, and automated checks that coding agents can use to build and verify browser games.</p>

<p lang="zh-CN">想给队友发一个试玩链接，可以按静态站点规划交付。如果目标是上架移动应用商店，项目文档明确把原生封装和发布适配留给开发者。本文依据 README 和许可证撰写，未运行构建或自动验收。<a href="https://github.com/daphne-capital/OpenGames">OpenGames 项目仓库</a></p>

<p lang="en">For a playtest link you can send to teammates, plan around the static site export. If your target is a mobile app store, budget separately for native wrapping and release integration, which the project leaves to developers. This write-up draws on the README and license without running a build or the automated checks. <a href="https://github.com/daphne-capital/OpenGames">OpenGames repository</a></p>
