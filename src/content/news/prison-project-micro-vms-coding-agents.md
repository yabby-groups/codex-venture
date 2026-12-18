---
category: "coding"
summaryEn: "Prison proposes per-project micro-VMs for coding sessions, with different prerequisites on Apple Silicon and Linux."
summaryZh: "Prison 提议用项目级 micro-VM 运行编码会话；Apple Silicon 与 Linux 的运行前提各不相同。"
tags: ["micro-vm", "coding-agents", "isolation"]
titleEn: "Prison puts coding sessions in project-level micro-VMs"
titleZh: "Prison 用项目级 micro-VM 隔离编码会话"
type: "insights"
version: "README 截至 2026-12-18"
verified: "2026-12-19"
status: "current"
tested: false
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2026-12-19T04:05:15+08:00"
sources: [{"title": "Show HN: Prison – AI-assisted coding in isolated per-project micro-VMs", "url": "https://github.com/gjazali/prison"}]
---
<p lang="zh-CN">想限制编码工具接触宿主机文件时，<a href="https://github.com/gjazali/prison">Prison</a> 提供的思路是按项目在 micro-VM 中运行交互式会话。项目 README 将自动管理虚拟机、文件挂载和网络出口规则列为目标，并支持用项目级 <code>prison.toml</code> 配置行为。</p>

<p lang="en">For developers who want to limit a coding tool’s access to host files, <a href="https://github.com/gjazali/prison">Prison</a> proposes running interactive sessions in per-project micro-VMs. Its README describes automating VM maintenance, file mounts, and network egress rules, with a project-level <code>prison.toml</code> for configuration.</p>

<p lang="zh-CN">平台条件值得先看：Apple Silicon Mac 使用系统的 Virtualization.framework；Linux 主机需要支持 KVM 的 CPU、通过 <code>kvm</code> 组访问 <code>/dev/kvm</code>，还需要 Firecracker。README 称架构及 Inmate 编写文档仍在编写中。这里介绍的是项目声明的设计，本站没有运行或验证其隔离效果，也不能据此保证安全。</p>

<p lang="en">Check the platform requirements first: on Apple Silicon Macs, Prison uses the system’s Virtualization.framework. On Linux, the host needs a KVM-capable CPU, access to <code>/dev/kvm</code> through the <code>kvm</code> group, and Firecracker. The README says architecture and Inmate authoring documentation is still in progress. These are the project’s stated design and requirements; we have not run it or verified its isolation properties.</p>
