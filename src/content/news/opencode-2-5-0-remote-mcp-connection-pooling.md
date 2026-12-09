---
category: "coding"
summaryEn: "OpenCode can now share one remote MCP connection across directories. The server’s protocol version and the configuration in each directory determine which connections can be shared."
summaryZh: "同时打开多个仓库时，OpenCode 可以复用远程 MCP 连接。能否合并取决于协议版本和各目录中的服务器配置。"
tags: ["opencode", "mcp", "git-worktree"]
titleEn: "OpenCode 2.5.0 shares remote MCP connections across directories"
titleZh: "OpenCode 2.5.0 可让多个目录共用一条远程 MCP 连接"
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2026-12-09T14:00:39+08:00"
sources: [{"title": "v2.5.0", "url": "https://github.com/anomalyco/opencode/releases/tag/v2.5.0"}]
---
<p lang="zh-CN">同时打开十个 Git worktree，如果它们用相同配置接入同一台远程 MCP 服务器，而服务器使用 2026-07-28 版 MCP 协议，OpenCode v2.5.0 会让这十个目录共用一条连接。此前，每个打开的目录都会各建一条。OpenCode 于 2026 年 12 月 9 日发布这一版本。</p>

<p lang="en">Open ten Git worktrees with the same configuration for a remote MCP server, and OpenCode v2.5.0 will share one connection across all ten, provided the server uses the 2026-07-28 version of the MCP protocol. Previously, each open directory established its own connection. OpenCode released the update on December 9, 2026.</p>

<p lang="zh-CN">升级后排查连接数，先看服务器用的协议版本，再对照各目录的服务器配置。两处条件都符合时，多个目录就可以复用连接。如果某台服务器需要为每个目录保留独立连接，可在该服务器的配置中设置 <code>pool: false</code>。</p>

<p lang="en">When checking connection counts after upgrading, start with the server’s protocol version, then compare its configuration across directories. If both conditions are met, those directories can share a connection. If you need a separate connection per directory for a particular server, set <code>pool: false</code> in that server’s configuration.</p>
