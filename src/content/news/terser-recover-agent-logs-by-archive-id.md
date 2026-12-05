---
category: "open-source"
summaryEn: "Terser can search retained output across sessions when it knows the workspace. An archive ID can also reopen older records that search leaves out."
summaryZh: "Terser 能跨会话搜索工作区来源已知的输出。旧归档即使没有进入搜索索引，只要还留着归档 ID，就能展开保留的原文。"
tags: ["terser", "coding-agents", "logs", "archives"]
titleEn: "Terser Can Recover an Agent’s Retained Log by Archive ID"
titleZh: "换了会话，Terser 可以按归档 ID 找回保留的日志原文"
editorial: {"score": 74, "tier": "standard", "audience": "core"}
published: "2026-12-05T08:10:34+08:00"
sources: [{"title": "HyperExtendedReality/terser", "url": "https://github.com/HyperExtendedReality/terser"}]
---
<p lang="zh-CN">换了会话才发现 Agent 压缩后的日志省掉了报错原文？如果 Terser 保留了那段输出，可以按项目范围搜索历史记录，找到归档 ID 后用 <code>terse expand &lt;archive-id&gt;</code> 展开保留的全文。手里已有 ID，就可以直接展开，旧归档也适用。</p>

<p lang="en">If an agent’s compressed log left out the exact error you need in a later session, Terser can help you recover it when the output has been retained. Search the history for the project, then run <code>terse expand &lt;archive-id&gt;</code> with the matching archive ID to see the full retained text. If you already have the ID, you can go straight to that command, even for an older archive.</p>

<p lang="zh-CN">搜不到时，先看这段输出是否有工作区来源记录。项目 README 说，跨会话搜索只索引来源已知的输出，搜索范围取自记录的项目目录或进程工作目录。这层范围由 Terser 在本地筛选。若结果带有 <code>scan_truncated</code>，说明扫描达到了 1,000 次匹配的上限。</p>

<p lang="en">If the search comes up empty, check whether the output was recorded with a known workspace. The README says cross-session search only indexes output with that information. Terser filters locally using the recorded project directory or the process’s working directory. A <code>scan_truncated</code> flag means the search reached its scan limit of 1,000 occurrences.</p>

<p lang="zh-CN">Terser 的 GitHub 仓库创建于 2026 年 11 月 26 日。上述操作来自标示版本为 1.2.0 的项目 README，未运行验证。<a href="https://github.com/HyperExtendedReality/terser">Terser 项目仓库</a></p>

<p lang="en">Terser’s GitHub repository was created on November 26, 2026. The workflow above comes from the project README, which displays version 1.2.0. We haven’t run it. <a href="https://github.com/HyperExtendedReality/terser">Terser repository</a></p>
