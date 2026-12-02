---
category: "models"
summaryEn: "A preprint reports 64.2% recall for occluded files in a model-generated desktop. Terminal-text recognition reached 50.1%, a separate measure of what users can read back."
summaryZh: "一篇预印本报告，生成式桌面在 64.2% 的试次中记住了被遮挡的文件。终端文字识别准确率达到 50.1%，衡量的是画面中的文字能否被正确读出。"
tags: ["world-models", "desktop-interfaces", "ocr"]
titleEn: "A model-generated desktop remembered covered files in 64.2% of trials"
titleZh: "模型生成的桌面，在 64.2% 的试次中记住了被遮挡的文件"
editorial: {"score": 76, "tier": "standard", "audience": "core"}
published: "2026-12-02T18:00:51+08:00"
sources: [{"title": "Interactive Neural Computers", "url": "https://arxiv.org/abs/2611.32811"}]
---
<p lang="zh-CN">桌面由模型一帧帧生成，把一份文件遮住之后，模型还能记住它吗？Ross Murphy、Marcel Hedman 和 Gabriel Brostow 在 11 月 24 日提交的预印本中报告，他们的 Interactive Neural Computer 在连续交互测试中有 64.2% 的试次成功回忆起被遮挡的文件。同组循环模型和滑动窗口基线最高为 56.0%，随机猜测为 33.3%。</p>

<p lang="en">When a model generates a desktop frame by frame, can it remember a file after you cover it up? In a preprint submitted November 24, Ross Murphy, Marcel Hedman, and Gabriel Brostow report that their Interactive Neural Computer recalled occluded files in 64.2% of trials during sustained interaction. The recurrent and sliding-window baselines reached at most 56.0%, against 33.3% by chance.</p>

<p lang="zh-CN">这个原型根据先前的画面和用户的鼠标、键盘操作生成下一帧，并用一个记忆模块保存离开画面的内容。作者还报告，终端文字的 OCR 准确率从 1.3% 提高到 50.1%。这个指标衡量的是生成画面里的文字能被识别得多准。看类似演示时，可以先遮住窗口再切回来核对内容，接着检查小字能否读清，最后单独复算终端里的结果。<a href="https://arxiv.org/abs/2611.32811">arXiv 预印本</a></p>

<p lang="en">The prototype takes earlier screens and the user’s mouse and keyboard actions as input, renders the next frame, and uses a memory module to hold content that has gone off-screen. The authors also report that terminal-text OCR accuracy rose from 1.3% to 50.1%, a measure of how accurately text can be read from the generated screen. In a demo, cover a window and return to it to check what persisted, inspect the small print, and verify terminal calculations separately. <a href="https://arxiv.org/abs/2611.32811">arXiv preprint</a></p>
