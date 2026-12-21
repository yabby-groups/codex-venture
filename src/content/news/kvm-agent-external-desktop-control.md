---
category: "open-source"
summaryEn: "KVM agent proposes connecting an agent to desktop software through an external Linux board that receives the display and sends keyboard and mouse input."
summaryZh: "KVM agent 提议用外接 Linux 板接收画面、发送键鼠输入，让 Agent 操作桌面软件；搭建需要硬件和 SSH 配置。"
tags: ["agents", "hardware", "desktop-automation"]
titleEn: "KVM agent proposes external keyboard and mouse control for desktop agents"
titleZh: "KVM agent 用外接硬件给桌面 Agent 收发画面和键鼠"
type: "open-source"
version: "README accessed 2026-12-21"
verified: "2026-12-21"
status: "current"
tested: false
project: "526fed14a4a073ad6ea61e2e02991522b7b081ab118c6d65717139af6d498f26"
editorial: {"score": 71, "tier": "standard", "audience": "core"}
published: "2026-12-21T22:00:47+08:00"
sources: [{"title": "Ponyissix/kvm-agent", "url": "https://github.com/Ponyissix/kvm-agent"}]
---
<p lang="zh-CN">没有 API 的桌面软件，也许可以通过外接键鼠交给 Agent 操作。<a href="https://github.com/Ponyissix/kvm-agent">KVM agent</a> 的作者提出用一块 Linux 小板接收电脑画面，再向电脑发送键盘和鼠标输入；项目提供 MCP 接口，供兼容的 Agent 连接。</p>

<p lang="en">A desktop application without an API may still be accessible to an agent through external keyboard and mouse input. The <a href="https://github.com/Ponyissix/kvm-agent">KVM agent</a> authors propose using a small Linux board to receive the computer’s display and send keyboard and mouse input back. The project provides an MCP interface for compatible agents.</p>

<p lang="zh-CN">按项目 README，搭建需要 Linux 板和全功能 USB-C 线；没有相应接口时可使用 HDMI 加 USB。读者还需在板上配置 SSH、放入公钥，并设置板的地址。项目采用 MIT 许可证；这些是作者对设计和搭建的描述，本站尚未验证实际运行效果。</p>

<p lang="en">According to the README, the setup needs a Linux board and a full-featured USB-C cable, or HDMI plus USB when the appropriate port is unavailable. It also requires SSH and a public key on the board, along with configuration of its address. The project uses the MIT license. These are the authors’ descriptions of the design and setup; we have not verified it in operation.</p>
