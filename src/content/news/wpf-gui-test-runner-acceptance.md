---
category: "coding"
summaryEn: "A WPF app opened under Wine 10, then its test driver failed to communicate. Use that case to set acceptance checks for a replacement runner and decide which changes need a Windows session."
summaryZh: "Wine 10 打开了 WPF 窗口，测试驱动却连不上应用。用这次案例定下迁移验收条件，再决定哪些改动该占用 Windows 测试会话。"
tags: ["wpf", "net-10", "wine", "gui-testing"]
titleEn: "Wine opened the WPF app. Could it run the GUI test?"
titleZh: "Wine 打开了 WPF 窗口，GUI 测试还要过哪几关？"
blocks: [{"items": [{"en": "Launch the WPF application and confirm that the window needed by the test opens.", "zh": "启动 WPF 应用，确认测试所需的窗口能打开。"}, {"en": "Attach the test driver and verify that it can communicate with the application.", "zh": "让测试驱动连接应用进程，确认两者能通信。"}, {"en": "Run a representative interaction. Check that focus lands in the intended window, input reaches the intended control, and the test can verify the resulting state.", "zh": "执行一个有代表性的交互，检查焦点是否落在目标窗口、输入是否送到目标控件，以及测试能否验证操作后的状态。"}, {"en": "Close the application and rerun the test to check that leftover windows or processes do not affect the next run.", "zh": "关闭应用并重跑一次，检查残留窗口或进程是否影响下一轮。"}], "kind": "steps", "title": {"en": "Four checks before moving a GUI test to another runner", "zh": "迁移 GUI 测试环境前的四道检查"}}]
type: "workflows"
version: ".NET 10 WPF and Codeer.Friendly case reported on 2026-12-05, covering Wine 10, Wine 11, and LiberNT under QEMU"
verified: "2026-12-07"
status: "current"
tested: false
editorial: {"score": 77, "tier": "standard", "audience": "adjacent"}
published: "2026-12-07T00:02:44+08:00"
sources: [{"title": "Why I Could Not Replace Windows GUI Testing with LiberNT and Wine", "url": "https://dev.to/loach2009/why-i-could-not-replace-windows-gui-testing-with-libernt-and-wine-32na"}]
---
<p lang="zh-CN">Wine 10 打开了 loach 的 .NET 10 WPF 应用窗口，负责驱动界面测试的 Codeer.Friendly 却报了通信失败。loach 在 WSL2、Ubuntu、Xvfb 和 Openbox 环境下记录了这个结果，最后保留 Windows 做 GUI 验证。对同时接收多个编码 Agent 改动的团队来说，可以用这个故障来定迁移的验收线：候选环境得能跑完一次真实的界面交互，并验证操作结果，才有资格接手这项测试。<a href="https://dev.to/loach2009/why-i-could-not-replace-windows-gui-testing-with-libernt-and-wine-32na">loach 的实验笔记</a></p>

<p lang="en">Wine 10 opened loach’s .NET 10 WPF application, but Codeer.Friendly, the GUI test driver, reported a communication failure. Loach recorded the result in a setup involving WSL2, Ubuntu, Xvfb, and Openbox, then kept Windows for GUI validation. If several coding agents share a small pool of Windows sessions, use that failure to set a migration gate. Require the candidate environment to complete a real UI interaction and verify its outcome before assigning it that test. <a href="https://dev.to/loach2009/why-i-could-not-replace-windows-gui-testing-with-libernt-and-wine-32na">Loach’s experiment notes</a></p>

<p lang="zh-CN">Windows 会话紧张时，可以沿用 loach 的安排。日常改动按需跑 GUI 测试，涉及高风险界面行为的改动做定向验证。例如，改了焦点切换，就把对应的键盘操作排进 Windows 测试。把尚未运行的改动明确标成「未做 GUI 验证」，并保留定期回归和发布前验证的时段。</p>

<p lang="en">When Windows sessions are scarce, follow loach’s scheduling approach. Keep GUI tests opt-in for routine changes and reserve targeted validation for changes that affect high-risk UI behavior. For example, if a change alters how focus moves, schedule the affected keyboard interaction on Windows. Record changes still awaiting a run as “GUI validation pending,” and keep time for periodic regression runs and release checks.</p>

<p lang="zh-CN">同一篇笔记还记录了两个更早的卡点。LiberNT 在 QEMU 里启动了原生 Win32 应用，但自包含部署的 .NET 10 控制台程序未能启动。Wine 11 能启动控制台程序，WPF 应用却在启动时抛出 <code>UriFormatException</code>。这些记录只覆盖 loach 的环境。原文缺少精确构建号和复现日志，故障原因也尚未完全查明。</p>

<p lang="en">Loach’s notes record two failures at an earlier stage. LiberNT under QEMU started a native Win32 app, but a self-contained .NET 10 console app failed to start. Wine 11 started the console app, while the WPF app raised a <code>UriFormatException</code> during startup. These results are specific to loach’s setup. The post omits exact build numbers and reproduction logs, and the causes remain unresolved.</p>
