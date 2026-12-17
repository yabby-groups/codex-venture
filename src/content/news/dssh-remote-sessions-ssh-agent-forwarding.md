---
category: "coding"
summaryEn: "dssh aims to reconnect remote terminal sessions and keep SSH agent forwarding usable after a laptop sleeps. Its author explains the socket problem; the README documents the dependencies and a keystroke-loss limitation."
summaryZh: "dssh 试图在笔记本休眠后接回远程终端，并让 SSH agent 转发继续可用。作者解释了旧 socket 问题，README 则列出服务端依赖和按键可能丢失的限制。"
tags: ["ssh", "tmux", "remote-development"]
titleEn: "dssh reconnects remote sessions and refreshes SSH agent forwarding"
titleZh: "远程会话接回来了，SSH agent 还能用吗？dssh 给 socket 一个稳定地址"
type: "insights"
version: "项目 README，2026-12-17 核查"
verified: "2026-12-17"
status: "current"
tested: false
editorial: {"score": 71, "tier": "standard", "audience": "core"}
published: "2026-12-17T12:08:59+08:00"
sources: [{"title": "Show HN: Dssh – Durable SSH sessions with working agent forwarding", "url": "https://github.com/tasn/dssh"}]
---
<p lang="zh-CN">笔记本合盖后重新连上远程工作站，tmux 会话可能还在，但其中转发的 SSH agent 却可能指向旧连接的 socket。dssh 项目作者 tasn 说，自己在远程机器上运行耗时的 Rust 编译和 AI agent 时反复遇到这个问题，于是做了一个在重连时接回会话的工具。</p>

<p lang="en">After a laptop wakes and reconnects to a remote workstation, a tmux session may still be running while its forwarded SSH agent points to the old connection’s socket. The author of dssh, tasn, says this kept happening while running long Rust builds and AI agents remotely, prompting the creation of a tool that reconnects to the session.</p>

<p lang="zh-CN">作者介绍，dssh 使用 SSH 自带的保活机制检测断线，重连时接回同一个 tmux 会话；它还为每个会话设置稳定的 SSH_AUTH_SOCK，并在重连后将其指向最新的转发 socket，让会话里的程序继续使用 SSH agent。README 称，它调用本机原有的 SSH 客户端，因此可以沿用 SSH 配置、ProxyJump、密钥和 known_hosts；远端需要 sh 以及 tmux、screen 或 zellij，无须额外守护进程、开放端口或 root 权限。</p>

<p lang="en">According to the author, dssh uses SSH’s own keepalives to detect disconnections and reattaches to the same tmux session. It gives each session a stable SSH_AUTH_SOCK and repoints it to the latest forwarded socket on reconnection, allowing programs in the session to keep using the SSH agent. The README says dssh runs the local SSH client, preserving existing configuration, ProxyJump, keys, and known_hosts. The remote machine needs sh and tmux, screen, or zellij, but no extra daemon, open port, or root access.</p>

<p lang="zh-CN">项目 README 提供了用 Cargo 构建的方式：在项目源码目录运行 <code>cargo build --release</code>，再将生成的 <code>target/release/dssh</code> 放入本机 PATH。连接时用 <code>dssh [user@]host</code> 代替 ssh。断线前刚输入的按键可能丢失：dssh 无法确定服务器是否收到，因此不会重放。以上依据<a href="https://github.com/tasn/dssh">项目文档</a>和作者自述整理，编辑部未运行该工具。</p>

<p lang="en">The README describes building from the project source with <code>cargo build --release</code>, then placing the resulting <code>target/release/dssh</code> on the local PATH. Connect with <code>dssh [user@]host</code> in place of ssh. Keystrokes entered just before a connection dies may be lost: dssh cannot tell whether the server received them, so it does not replay them. This account draws on the <a href="https://github.com/tasn/dssh">project documentation</a> and the author’s description; we have not run the tool.</p>
