---
category: "coding"
summaryEn: "A camera library grew out of a projected-prey game for cats. Its agent demo uses a simulated camera, while the author has tested physical hardware on the Tiny 2 Lite."
summaryZh: "为了给猫制作投影追逐游戏，作者写了一个摄像头控制库。代理演示使用模拟摄像头，实机测试目前仅覆盖 Tiny 2 Lite。"
tags: ["python", "camera", "agents", "open-source"]
titleEn: "A cat game led to a camera control library for AI agents"
titleZh: "为了给猫做游戏，他写了一个让 AI 代理转动摄像头的库"
type: "insights"
version: "Tiny 2 and Tiny 2 Lite; Python 3.11–3.14"
verified: "2026-12-27"
status: "current"
tested: false
editorial: {"score": 69, "tier": "standard", "audience": "core"}
published: "2026-12-27T04:05:19+08:00"
sources: [{"title": "Show HN: Control an OBSBOT Tiny 2 webcam from Python or an AI agent", "url": "https://github.com/dougcalobrisi/obsbot-tiny2"}]
---
<p lang="zh-CN">为了给猫做一个追逐地面投影的游戏，Doug Calobrisi 需要一台能用程序转动的摄像头。他为此写了 <a href="https://github.com/dougcalobrisi/obsbot-tiny2">obsbot-tiny2</a>：这个 Python 库可控制 OBSBOT Tiny 2 系列摄像头的云台、变焦和对焦，也面向希望让 AI 助手操作摄像头的开发者。</p>

<p lang="en">Doug Calobrisi needed a programmable camera for a game that would let his cats chase projected prey across the floor. He built <a href="https://github.com/dougcalobrisi/obsbot-tiny2">obsbot-tiny2</a>, a Python library for controlling the gimbal, zoom and focus of OBSBOT Tiny 2 series cameras, including from an AI assistant.</p>

<p lang="zh-CN">项目文档列出的环境是 Linux 或 macOS，以及 Python 3.11 至 3.14。演示中是真实代理控制模拟摄像头，并非实机操作；Calobrisi 表示目前只在 Tiny 2 Lite 上测试过，普通 Tiny 2 使用相同协议和命令仍是他的预期。以上基于项目资料，本站未运行测试。</p>

<p lang="en">The project lists Linux or macOS and Python 3.11 through 3.14 as its supported environment. Its demonstration shows a real agent controlling a simulated camera, not physical hardware. Calobrisi says he has tested only the Tiny 2 Lite so far; he expects the regular Tiny 2 to use the same protocol and commands. This account is based on project materials; we have not run it.</p>
