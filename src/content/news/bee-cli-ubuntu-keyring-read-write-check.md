---
category: "coding"
summaryEn: "A dummy value checks whether Secret Service can store and retrieve data in the terminal where you plan to run Bee CLI."
summaryZh: "用一个测试值确认准备运行 Bee CLI 的终端会话能否通过 Secret Service 写入和读回数据。"
tags: ["bee-cli", "ubuntu", "gnome-keyring", "secret-service"]
titleEn: "Check Bee CLI’s keyring with a dummy value on Ubuntu 24.04"
titleZh: "在 Ubuntu 24.04 上用测试值排查 Bee CLI 的 keyring"
blocks: [{"code": "printf '%s' 'test-value' | secret-tool store --label='Bee CLI keyring test' app bee-cli-keyring-test\nsecret-tool lookup app bee-cli-keyring-test", "file": "", "kind": "code", "language": "bash", "title": {"en": "Write and read a dummy secret in the same session", "zh": "在同一会话写入并读回测试值"}}]
type: "tutorials"
version: "Ubuntu 24.04, temporary D-Bus session with GNOME Keyring"
verified: "2026-12-01"
status: "current"
tested: false
editorial: {"score": 66, "tier": "standard", "audience": "core"}
published: "2026-12-01T12:04:32+08:00"
sources: [{"title": "How to setup Bee CLI (@beeai/cli) on your Ubuntu 24.04", "url": "https://dev.to/ma2shita/how-to-setup-bee-cli-beeaicli-on-your-ubuntu-2404-cpi"}]
---
<p lang="zh-CN">在 Ubuntu 24.04 上排查 Bee CLI 的凭据存储时，先在准备运行 CLI 的终端写入一个测试值，再读回来。Kohei (Max) MATSUSHITA 在自己的配置记录中，用临时 D-Bus 会话里的 GNOME Keyring 为 <code>@beeai/cli</code> 提供 Secret Service，并用 <code>secret-tool</code> 检查读写。<a href="https://dev.to/ma2shita/how-to-setup-bee-cli-beeaicli-on-your-ubuntu-2404-cpi">作者的配置记录</a></p>

<p lang="en">When troubleshooting Bee CLI credential storage on Ubuntu 24.04, write and read back a dummy value in the terminal where you plan to run the CLI. In his setup notes, Kohei (Max) MATSUSHITA used GNOME Keyring in a temporary D-Bus session to provide Secret Service for <code>@beeai/cli</code>, then checked reads and writes with <code>secret-tool</code>. <a href="https://dev.to/ma2shita/how-to-setup-bee-cli-beeaicli-on-your-ubuntu-2404-cpi">Author’s setup notes</a></p>

<p lang="zh-CN">先确认已有 <code>secret-tool</code>，并且已在该临时会话中启动并解锁 GNOME Keyring。执行下方两条命令，第二条应返回 <code>test-value</code>。如果写入或读回失败，先检查当前 shell 是否还在同一个 D-Bus 会话中，以及 keyring 是否已解锁。能读回就可以在同一会话继续排查 Bee 登录。这项检查只覆盖当前会话中 Secret Service 对测试值的读写。</p>

<p lang="en">Make sure <code>secret-tool</code> is available and GNOME Keyring is running and unlocked in that temporary session. Run the two commands below. The second should return <code>test-value</code>. If either operation fails, check that the shell is still in the same D-Bus session and that the keyring is unlocked. If the value comes back, continue troubleshooting Bee sign-in in that same session. This check covers only whether Secret Service can store and retrieve the dummy value in the current session.</p>
