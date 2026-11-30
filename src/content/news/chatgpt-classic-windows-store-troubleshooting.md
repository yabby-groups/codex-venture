---
category: "models"
summaryEn: "Reset the Store cache if the Store itself won’t open. If it opens but the ChatGPT update fails, save the error and check the Windows build and any organization download restrictions."
summaryZh: "商店也打不开时，可以尝试重置商店缓存。商店能打开但 ChatGPT 更新失败时，先记下报错，再核对系统版本和组织的下载限制。"
tags: ["chatgpt-classic", "windows-10", "microsoft-store", "troubleshooting"]
titleEn: "ChatGPT Classic won’t open or reinstall on Windows 10? Check the Microsoft Store first"
titleZh: "ChatGPT Classic 打不开又重装失败？先看 Microsoft Store 能不能打开"
type: "tutorials"
version: "ChatGPT Classic for Windows 10 (x64 and ARM64, build 17763.0 or later)"
verified: "2026-11-30"
status: "current"
tested: false
editorial: {"score": 67, "tier": "standard", "audience": "core"}
published: "2026-11-30T18:49:42+08:00"
sources: [{"title": "ChatGPT Windows app is not opening and reinstall fails", "url": "https://superuser.com/questions/1940769/chatgpt-windows-app-is-not-opening-and-reinstall-fails"}, {"title": "Official product support", "url": "https://support.microsoft.com/en-us/account-billing/microsoft-store-doesn-t-open-126a875d-8b72-def1-0af6-d325276a058b"}, {"title": "Official OpenAI Help Center", "url": "https://help.openai.com/en/articles/9982051-using-the-chatgpt-windows-app"}]
---
<p lang="zh-CN">如果 Windows 10 上点开 ChatGPT Classic 没反应，重装又卡在 Microsoft Store，先从「开始」菜单搜索并打开 Microsoft Store。商店能否单独启动，决定微软的商店启动排查步骤是否适用。<a href="https://support.microsoft.com/en-us/account-billing/microsoft-store-doesn-t-open-126a875d-8b72-def1-0af6-d325276a058b">微软支持文档</a></p>

<p lang="en">If ChatGPT Classic does nothing when you launch it on Windows 10 and reinstalling stalls in the Microsoft Store, search for Microsoft Store in Start and try opening it on its own. The result tells you whether Microsoft’s Store launch troubleshooting applies. <a href="https://support.microsoft.com/en-us/account-billing/microsoft-store-doesn-t-open-126a875d-8b72-def1-0af6-d325276a058b">Microsoft Support</a></p>

<p lang="zh-CN">如果商店也打不开，按 Windows 键 + R，在「运行」窗口输入 <code>wsreset.exe</code>，再选「确定」。按微软文档描述，空白命令提示符窗口会在约 10 秒后关闭，随后商店应自动打开。如果商店仍打不开，微软还建议检查 Windows 更新、系统时间和地区设置。商店恢复后，可以再试一次 ChatGPT 更新，看看原来的安装错误是否还会出现。<a href="https://support.microsoft.com/en-us/account-billing/microsoft-store-doesn-t-open-126a875d-8b72-def1-0af6-d325276a058b">微软的商店启动排查步骤</a></p>

<p lang="en">If the Store also fails to open, press Windows key + R, enter <code>wsreset.exe</code> in the Run dialog, and select OK. Microsoft says a blank Command Prompt window should close after about 10 seconds and the Store should open automatically. If it still won’t open, Microsoft also suggests checking Windows Update and your time and region settings. Once the Store opens, retry the ChatGPT update to see whether the original installation error returns. <a href="https://support.microsoft.com/en-us/account-billing/microsoft-store-doesn-t-open-126a875d-8b72-def1-0af6-d325276a058b">Microsoft’s Store launch troubleshooting</a></p>

<p lang="zh-CN">如果商店能打开，但 ChatGPT 更新还是失败，记下完整报错和错误代码（如果有），再核对 Windows 的内部版本和系统架构。OpenAI 为 Classic 列出的要求是 Windows 10 系统内部版本 17763.0 或更高，支持 x64 和 ARM64。如果设备由公司或学校管理，可以带着这些信息请 IT 确认 Store 下载是否受限。OpenAI 的说明指出，组织可通过 Intune 等设备管理工具部署应用。如果看到两个 ChatGPT 桌面应用，或打算安装新版，从 Classic 帮助页进入 OpenAI 指向的新版迁移说明。<a href="https://help.openai.com/en/articles/9982051-using-the-chatgpt-windows-app">OpenAI 的 Windows 应用说明</a></p>

<p lang="en">If the Store opens but the ChatGPT update still fails, save the full error message and any error code, then check your Windows build and system architecture. OpenAI lists Windows 10 build 17763.0 or later on x64 or ARM64 for Classic. On a work or school device, share those details with IT and ask whether Store downloads are restricted. OpenAI says organizations can deploy the app through device management tools such as Intune. If you see two ChatGPT desktop apps or plan to install the newer one, follow the migration guide linked from OpenAI’s Classic help page. <a href="https://help.openai.com/en/articles/9982051-using-the-chatgpt-windows-app">OpenAI’s Windows app documentation</a></p>
