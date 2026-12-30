---
category: "open-source"
summaryEn: "A documented agent skill uses a bundled local converter to turn Ichitaro JTD files into Markdown, with table and image extraction."
summaryZh: "一个代理 Skill 通过随包提供的本地工具，将一太郎 JTD 文档转成 Markdown，并支持提取表格和图片。"
tags: ["agent-skills", "jtd", "markdown", "codex"]
titleEn: "A local agent skill for converting old Ichitaro files to Markdown"
titleZh: "不用安装一太郎，让代理把旧 JTD 文档转成 Markdown"
type: "skills"
version: "README as verified 2026-12-30"
verified: "2026-12-31"
status: "current"
tested: false
project: "5cbbbe6289c3184364fe766594637fb0e3ed9d60097dda12a0de8046af298253"
editorial: {"score": 70, "tier": "standard", "audience": "core"}
published: "2026-12-31T00:00:29+08:00"
sources: [{"title": "igapyon/miku-jtd2md-skills", "url": "https://github.com/igapyon/miku-jtd2md-skills"}]
---
<p lang="zh-CN">想检索或迁移旧的一太郎文档，可以试试 igapyon 的 <a href="https://github.com/igapyon/miku-jtd2md-skills">miku-jtd2md-skills</a>：项目说明称，它让能运行本地命令的 AI 代理调用随包提供的转换工具，把 JTD 文件转成 Markdown，并可提取表格和图片，无需安装一太郎。Skill 本身提供的是调用工具和检查结果的操作指引。</p>

<p lang="en">For searching or migrating old Ichitaro documents, igapyon’s <a href="https://github.com/igapyon/miku-jtd2md-skills">miku-jtd2md-skills</a> offers a way to ask an AI agent with local command access to run a bundled converter. The project says it turns JTD files into Markdown and can extract tables and images without installing Ichitaro. The skill itself guides the agent through running the tool and checking its output.</p>

<p lang="zh-CN">按项目 README，从 Releases 下载并解压 ZIP 后，将其中的 <code>skills/igapyon-miku-jtd2md</code> 文件夹复制到代理的技能目录；Codex 的目录是 <code>~/.codex/skills/igapyon-miku-jtd2md/</code>。把文档放在代理可读取的位置，再要求它转换并报告警告。需要 Node.js 22 或更高版本，或 Java 8 或更高版本；每次处理一个本地 JTD 文件，上限为 64 MiB。重新运行时应指定新的输出路径，以保护已有文件。</p>

<p lang="en">According to the README, download and unpack the ZIP from Releases, then copy its <code>skills/igapyon-miku-jtd2md</code> folder into the agent’s skills directory; for Codex, that is <code>~/.codex/skills/igapyon-miku-jtd2md/</code>. Put the document somewhere the agent can read it, then ask for a conversion and any warnings. The tool requires Node.js 22 or later, or Java 8 or later, and handles one local JTD file of up to 64 MiB at a time. Choose a new output path when rerunning it to protect existing files.</p>

<p lang="zh-CN">项目称转换和 Skill 的启动过程在本机完成，不需要上传文档或额外联网；代理自身是否通信取决于所用服务及配置。这是一篇基于项目文档的介绍，转换效果尚未经本站实测。</p>

<p lang="en">The project says the skill’s startup and conversion run locally without uploading the document or making additional network requests. Whether the agent itself communicates over a network depends on its service and configuration. This account is based on the project documentation; Codex Venture has not tested the conversion.</p>
