---
category: "open-source"
summaryEn: "Scrub replaces repeated secrets with matching placeholders so an agent can trace a value across sanitized configs and logs. The project is still in development."
summaryZh: "scrub 给重复出现的敏感值分配一致的占位符，让 Agent 能在脱敏后的配置和日志之间追踪同一个值。项目仍在开发中。"
tags: ["scrub", "redaction", "coding-agents"]
titleEn: "Scrub keeps matching secrets traceable after redaction"
titleZh: "scrub 用一致的占位符保留跨文件排错线索"
type: "open-source"
version: "Repository documentation reviewed 2026-12-12"
verified: "2026-12-13"
status: "current"
tested: false
project: "35faf90f4198f6591023c2845160df96ffb94ce43955a8a1366fa7284071097b"
editorial: {"score": 74, "tier": "standard", "audience": "core"}
published: "2026-12-13T08:01:00+08:00"
sources: [{"title": "xkbm/scrub", "url": "https://github.com/xkbm/scrub"}]
---
<p lang="zh-CN">配置里的 API 密钥和报错里打印出的值如果都变成 <code>***</code>，编码 Agent 就很难判断两处原来是不是同一个值。按 scrub 的 README，同一个敏感值会被替换成一致的占位符。拿合成数据举例，如果脱敏后的配置和报错都出现 <code>SECRET_A</code>，Agent 就能沿着这个标记追查它在两处出现的位置。</p>

<p lang="en">When an API key in a config file and a value printed in an error both become <code>***</code>, a coding agent loses the clue that they may have been the same value. The scrub README describes a replacement scheme that gives the same sensitive value the same placeholder. In a synthetic example, if both the sanitized config and the error contain <code>SECRET_A</code>, the agent can trace that identifier across the two files.</p>

<p lang="zh-CN">项目文档列出了离线脱敏和 OpenCode 集成。可以先用两份含有同一虚构密钥的文件试用，检查脱敏后的标记能否对应起来。这个示例依据文档编写，未运行工具或核验真实请求中的凭据注入与错误输出。维护者也注明项目仍在开发，暂不建议用于生产。<a href="https://github.com/xkbm/scrub">项目仓库与 README</a></p>

<p lang="en">The project documents offline sanitization and an OpenCode integration. To try the matching behavior, start with two files containing the same made-up key and check whether the placeholders line up. This example is based on the documentation. We did not run the tool or verify credential injection and error output for live requests. The maintainer advises against production use while the project is under development. <a href="https://github.com/xkbm/scrub">Project repository and README</a></p>
