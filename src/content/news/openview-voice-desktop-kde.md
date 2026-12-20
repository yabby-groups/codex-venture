---
category: "open-source"
summaryEn: "OpenView supports voice-driven desktop use with local models, but its main platform is KDE Plasma 6 and Windows model-driven tasks remain untested."
summaryZh: "OpenView 支持用语音和本地模型操作桌面，主要面向 KDE Plasma 6；Windows 上尚未完成模型驱动的完整任务测试。"
tags: ["desktop-automation", "voice", "local-models"]
titleEn: "OpenView brings voice desktop control to KDE, with Windows still early"
titleZh: "OpenView 用语音操作 KDE 桌面，Windows 支持仍处早期"
editorial: {"score": 76, "tier": "standard", "audience": "core"}
published: "2026-12-21T04:00:52+08:00"
sources: [{"title": "MFaiqKhan/OpenView", "url": "https://github.com/MFaiqKhan/OpenView"}]
---
<p lang="zh-CN"><a href="https://github.com/MFaiqKhan/OpenView">OpenView</a> 想让用户通过语音指挥桌面，也支持使用不离开本机的模型。项目将 Linux 上的 KDE Plasma 6 作为主要平台，支持 Wayland 或 X11；Windows 版本仍处于早期。</p>

<p lang="en"><a href="https://github.com/MFaiqKhan/OpenView">OpenView</a> aims to let people operate a desktop by voice, including with a model that stays on the computer. Its main platform is KDE Plasma 6 on Linux, using Wayland or X11; Windows support is still early.</p>

<p lang="zh-CN">响应速度是尝试前需要接受的取舍：README 称每步约需 1–5 秒，取决于模型；实时模式每秒观察一帧。项目还表示，Windows 上的自动桌面测试通过，但尚未在那里用模型运行完整任务。工具说话时麦克风会静音，因此要等它说完再说“stop”，或按停止按钮。项目采用 MIT 许可；本文依据项目资料，未实际运行。</p>

<p lang="en">Speed is a practical constraint: the README says each step takes roughly 1–5 seconds depending on the model, and live mode observes one frame per second. The project also says its automated Windows desktop test passes, but no full tasks with a model have run there yet. The microphone is muted while OpenView speaks, so users must wait until it finishes to say “stop” or press the Stop button. The project is MIT-licensed; this account is based on its documentation, not a hands-on test.</p>
