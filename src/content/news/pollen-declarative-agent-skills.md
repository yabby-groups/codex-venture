---
category: "coding"
summaryEn: "Pollen describes Git, local and discovery-index sources in one configuration, with revision pins for Git-hosted Skills."
summaryZh: "Pollen 用一份配置描述 Git、本地目录和发现索引中的 Skills，并支持将 Git 来源固定到指定修订。"
tags: ["agent-skills", "coding-agents", "open-source"]
titleEn: "Pollen puts shared Agent Skills sources in one configuration"
titleZh: "Pollen 用一份配置管理共享的 Agent Skills 来源"
type: "insights"
version: "pollen.yaml version 2"
verified: "2026-12-27"
status: "current"
tested: false
editorial: {"score": 64, "tier": "standard", "audience": "core"}
published: "2026-12-27T08:13:38+08:00"
sources: [{"title": "Pollen – Pin your coding agent's skills to a commit", "url": "https://github.com/groupbees/pollen"}]
---
<p lang="zh-CN">维护多份编码 Agent Skills 时，Pollen 提供了一个集中声明来源的方式：项目将 Git 仓库、本地目录和发布发现索引的来源写入同一份 pollen.yaml，再用命令部署配置中声明的内容。项目页面称，Git 来源可以固定到指定修订，方便团队明确共享的是哪个版本。</p>

<p lang="en">Pollen offers a way to declare coding-agent Skills sources in one place. Its project page describes a pollen.yaml file that can list Git repositories, local directories, and origins publishing discovery indexes; a command then deploys what the configuration declares. Git sources can be pinned to a revision, giving a team a specific version to share.</p>

<p lang="zh-CN">按照项目 README，macOS 和 Linux 用户可通过 Homebrew 安装，工作目录中的配置文件使用 version: 2，运行 pollen update 可部署其中声明的内容。这里的判断基于项目资料，未实际运行；现有材料不足以确认回滚、完整性校验或各 Agent 的具体部署方式。项目采用 Apache-2.0 许可，入口为 <a href="https://github.com/groupbees/pollen">Pollen 仓库</a>。</p>

<p lang="en">The README documents a Homebrew installation for macOS and Linux, a version: 2 configuration in the working directory, and pollen update to deploy its declarations. This assessment is based on project documentation, not a test run; the available material does not establish rollback, integrity verification, or the deployment details for individual agents. The project is Apache-2.0 licensed; see the <a href="https://github.com/groupbees/pollen">Pollen repository</a>.</p>
