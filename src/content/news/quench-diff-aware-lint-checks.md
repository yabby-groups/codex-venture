---
category: "coding"
summaryEn: "Quench lets you use a target branch as the comparison baseline and filter existing lint findings for a more focused pre-push check on AI-generated patches."
summaryZh: "Quench 支持用目标分支作比较基线并过滤已有 lint 告警，让 AI 补丁在推送前先收到针对本次改动的反馈。"
tags: ["lint", "git", "code-review"]
titleEn: "Quench helps surface a patch’s lint findings in a repository full of old warnings"
titleZh: "旧 lint 告警太多，Quench 让你先看这次补丁涉及的问题"
editorial: {"score": 75, "tier": "standard", "audience": "core"}
published: "2026-11-30T08:33:20+08:00"
sources: [{"title": "akhanatoon/quench", "url": "https://github.com/akhanatoon/quench"}]
---
<p lang="zh-CN">仓库里积了一批旧 lint 告警时，Quench 提供了一个按改动范围看检查结果的入口。Mert Can Akdoğan 在项目 README 里展示了如何把目标分支设为 Git 比较基线，以及如何压低已有 lint 告警的干扰。审核 AI 补丁时，可以先看这次修改涉及的告警，再把全量检查交给 CI。<a href="https://github.com/akhanatoon/quench">Quench 项目</a></p>

<p lang="en">When a repository has a backlog of lint warnings, Quench offers a way to focus verification on the diff. In the README, Mert Can Akdoğan shows how to use a target branch as the Git baseline and filter out existing lint findings. When reviewing an AI-generated patch, you can look at findings relevant to the change first and leave the full check to CI. <a href="https://github.com/akhanatoon/quench">Quench project</a></p>

<p lang="zh-CN">README 还列出了推送前的 Git 钩子。命令行默认在预热的 Docker 沙箱中运行，也可以改在宿主机执行。本文依据项目文档，未测量运行耗时。</p>

<p lang="en">The README also documents a pre-push Git hook. The CLI defaults to a warm Docker sandbox and can also run directly on the host. This account is based on the project documentation, with no runtime measurements.</p>
