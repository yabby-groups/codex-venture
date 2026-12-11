---
category: "coding"
summaryEn: "The Apple Silicon beta checks package requests that pass through its local proxy. Its separate credential-read guard is off by default."
summaryZh: "这个 Apple Silicon 测试版检查经过本地代理的依赖下载请求。独立的凭据读取保护默认关闭。"
tags: ["boxcop", "macos", "supply-chain-security"]
titleEn: "BoxCop checks coding agents’ package downloads on the Mac"
titleZh: "BoxCop 给 Mac 上的 Agent 依赖下载加一道本地检查"
type: "insights"
version: "Beta, Apple Silicon, macOS 14+"
verified: "2026-12-11"
status: "current"
tested: false
editorial: {"score": 72, "tier": "standard", "audience": "core"}
published: "2026-12-11T12:07:47+08:00"
sources: [{"title": "Show HN: BoxCop – Open-source local guardrails for AI coding agents on macOS", "url": "https://github.com/LIT-Protocol/boxcop"}]
---
<p lang="zh-CN">BoxCop 在编码 Agent 下载依赖的路上加了一道本地检查。按项目 README 的说明，它给 npm、pnpm 和 PyPI 提供本地注册表代理，在包请求经过代理时对照带签名的恶意包名单。名单可以在下载阶段拦截已有记录的包，检查范围取决于名单内容。</p>

<p lang="en">BoxCop adds a local check to the path a coding agent uses to download dependencies. Its README describes a registry proxy for npm, pnpm, and PyPI that checks requests passing through it against a signed malware feed. That gives it a chance to block listed packages at download time, with coverage bounded by the feed.</p>

<p lang="zh-CN">项目处于测试阶段，支持 Apple Silicon 和 macOS 14 及以上版本。README 还列出了安装脚本检查。凭据读取保护是单独的系统扩展功能，默认关闭。本文依据项目文档，未安装 BoxCop 或测试拦截效果。<a href="https://github.com/LIT-Protocol/boxcop">BoxCop 项目</a></p>

<p lang="en">The beta targets Apple Silicon Macs running macOS 14 or later. The README also lists install-script checks. Credential-read protection is a separate system extension feature and is off by default. This overview is based on the project documentation, without installing BoxCop or testing its blocking behavior. <a href="https://github.com/LIT-Protocol/boxcop">BoxCop repository</a></p>
