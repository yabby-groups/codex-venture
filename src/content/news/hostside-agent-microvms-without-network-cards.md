---
category: "agents"
summaryEn: "Hostside gives each client a Firecracker microVM with no network card and no credentials by default. Builds with dependencies already in place are a practical starting point."
summaryZh: "hostside 给每个客户端分配一台没有网卡、默认不带凭据的 Firecracker 微型虚拟机。评估时可以先从依赖已备齐的构建任务入手。"
tags: ["hostside", "firecracker", "sandboxing"]
titleEn: "Hostside gives coding agents microVMs without network cards"
titleZh: "hostside 给编码 Agent 分配没有网卡的微型虚拟机"
type: "open-source"
version: "Documented x86-64 Linux configuration with KVM and cgroups v2"
verified: "2026-12-13"
status: "current"
tested: false
project: "9429202587482fbe0ebdba85385e6bdee7e8dc4e17584baa7d5773992ef77ae9"
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2026-12-13T08:01:00+08:00"
sources: [{"title": "storkme/hostside", "url": "https://github.com/storkme/hostside"}]
---
<p lang="zh-CN">依赖已经备齐的编译和测试，可以作为评估 hostside 的第一批任务。按项目 README，hostside 在自管 Linux 主机上为每个客户端分配一台 Firecracker 微型虚拟机。这里的客户端指通过独立 Unix 套接字连接代理服务的一种身份。虚拟机有磁盘和工具链，没有网卡，默认也没有密钥或令牌。</p>

<p lang="en">Builds and tests with their dependencies already in place are natural first workloads to evaluate on hostside. Its README describes one Firecracker microVM per client on a Linux host you operate. A client here is a broker identity with its own Unix socket. The guest has a disk and toolchain, has no network card, and starts without keys or tokens by default.</p>

<p lang="zh-CN">部署需要 x86-64 Linux、可用的 <code>/dev/kvm</code> 和 cgroups v2。任务如果要联网取包，就需要单独安排这一步。按文档，操作者也可以显式允许指定的环境变量把凭据带进虚拟机，因此评估需要凭据的任务时，还要确定哪些值会进入来宾环境。本文依据文档，未运行或测试隔离边界。<a href="https://github.com/storkme/hostside">hostside 项目仓库与 README</a></p>

<p lang="en">Deployment requires x86-64 Linux, access to <code>/dev/kvm</code>, and cgroups v2. Jobs that fetch packages over the network need a separate plan for that step. The documentation also says operators can explicitly allow named environment variables to carry credentials into a guest, so credentialed tasks call for checking which values would cross that boundary. This write-up is based on the documentation, and we did not run hostside or test its isolation. <a href="https://github.com/storkme/hostside">hostside repository and README</a></p>
