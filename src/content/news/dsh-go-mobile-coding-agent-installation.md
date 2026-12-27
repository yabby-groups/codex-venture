---
category: "open-source"
summaryEn: "DSH Go lists an Android APK and an unsigned iOS IPA, making the installation tradeoff clear before developers try its coding-agent client."
summaryZh: "DSH Go 为安卓提供 APK，iOS 用户则需自行签名或从源码构建；先看清安装门槛再决定是否尝试。"
tags: ["dsh-go", "coding-agents", "mobile"]
titleEn: "DSH Go brings coding agents to phones, with an iOS signing hurdle"
titleZh: "DSH Go 把编程代理带到手机，iOS 安装需要自行签名"
editorial: {"score": 64, "tier": "standard", "audience": "core"}
published: "2026-12-27T08:23:36+08:00"
sources: [{"title": "ccch1mneyyy/dsh-Go", "url": "https://github.com/ccch1mneyyy/dsh-Go"}]
---
<p lang="zh-CN">想在手机上使用编程代理，DSH Go 给安卓和 iOS 用户提供了不同的安装路径：Android 8.0 及以上的 arm64 设备可下载 APK，iOS 15 及以上则需要自行签名未签名的 IPA，或从源码构建。</p>

<p lang="en">DSH Go offers different installation paths for developers who want a coding-agent client on their phone: Android 8.0 or later devices with arm64 can install an APK, while iOS 15 or later users need to self-sign an unsigned IPA or build from source.</p>

<p lang="zh-CN">这个于 2026 年 10 月 25 日创建的<a href="https://github.com/ccch1mneyyy/dsh-Go">社区客户端</a>面向 DeepSeek Harness 和其他编程代理。项目还列出 HarmonyOS、Windows、macOS 和 Linux 版本；核心代码采用 AGPL-3.0，SDK 和示例采用 MIT 许可。现有资料不足以确认各代理在手机本机运行或远程连接时的具体支持范围，本文未实际运行。</p>

<p lang="en">The <a href="https://github.com/ccch1mneyyy/dsh-Go">community client</a>, created on October 25, 2026, is intended for DeepSeek Harness and other coding agents. The project also lists HarmonyOS, Windows, macOS and Linux builds. Its core uses AGPL-3.0, while the SDK and examples use MIT. The available material does not establish which agents work locally on a phone or through a remote connection; we have not run the software.</p>
