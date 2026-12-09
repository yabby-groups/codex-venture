---
category: "open-source"
summaryEn: "A community hook revisits Chinese session titles at the end of each turn. Manual renames end automatic updates, and the desktop sidebar may need a conversation switch to show the result."
summaryZh: "这个社区 Hook 每轮结束时评估中文会话标题。手动改名后会停止接管，桌面侧栏则可能要切换会话才显示新标题。"
tags: ["codex", "hooks", "session-management"]
titleEn: "A Codex hook puts task status in Chinese session titles"
titleZh: "给 Codex 中文会话标题加上「待验证」"
type: "open-source"
version: "Repository documentation reviewed 2026-12-08"
verified: "2026-12-09"
status: "current"
tested: false
project: "c946b7e61b00401e08378f9e6538f2ef734362f59b7fd4c369b9a7451be7912e"
editorial: {"score": 77, "tier": "standard", "audience": "core"}
published: "2026-12-09T08:11:49+08:00"
sources: [{"title": "chongchong59699/codex-smart-title", "url": "https://github.com/chongchong59699/codex-smart-title"}]
---
<p lang="zh-CN">12 月 8 日收录的社区项目 codex-smart-title，可以给 Codex 会话的中文标题加上「进行中」或「待验证」这样的前缀。按项目 README 的说明，Hook 默认在首轮及后续每轮结束时评估标题。桌面侧栏有时要切换会话才会显示新标题，扫一眼能找到待验证的任务，但看到的可能还是上一次的状态。</p>

<p lang="en">Codex-smart-title, a community project recorded on December 8, 2026, adds status prefixes such as “in progress” or “awaiting verification” to Chinese Codex session titles. The README says the hook evaluates the title after the first turn and each subsequent turn by default. The desktop sidebar may only show the new title after you switch conversations, so a quick scan can help you find work to verify, but the status you see may be stale.</p>

<p lang="zh-CN">如果某条会话要靠固定名称找回来，可以手动改名。项目文档说，Hook 检测到人工改名后会停止管理这条会话。自动起名则在一个临时只读会话分支里进行，分支的工具被禁用，原对话里也不会多出一条起名消息。</p>

<p lang="en">If you rely on a fixed name to find a session later, you can rename it yourself. The project says the hook stops managing a conversation once it detects a manual rename. Automatic naming runs in a temporary read-only fork with tools disabled and leaves the original conversation free of naming prompts.</p>

<p lang="zh-CN">项目要求 Python 3.10 或更高版本，桌面桥接还需要 Node.js 18 或更高版本。Codex 端需要支持 Hook、app-server、临时只读分支和改名接口。按维护者的记录，Windows 是主要验证平台，macOS 和 Linux 上的实际会话集成仍待验证。本文依据项目文档整理，未运行集成测试。<a href="https://github.com/chongchong59699/codex-smart-title">项目仓库</a></p>

<p lang="en">The project requires Python 3.10 or later, and its desktop bridge also needs Node.js 18 or later. Codex needs to support hooks, app-server, ephemeral read-only forks, and the renaming interface. The maintainers primarily validated Windows. Live session integration on macOS and Linux remains unverified. This write-up is based on the project documentation, with no integration testing by Codex Venture. <a href="https://github.com/chongchong59699/codex-smart-title">Project repository</a></p>
