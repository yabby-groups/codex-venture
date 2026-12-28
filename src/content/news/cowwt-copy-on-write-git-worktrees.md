---
category: "open-source"
summaryEn: "Cowwt uses copy-on-write to reduce duplicated data across Git worktrees; its noncommercial license matters before a team adopts it."
summaryZh: "cowwt 用写时复制减少 Git worktree 之间的重复数据；团队考虑采用前，还需注意其非商业许可证。"
tags: ["git", "worktree", "developer-tools"]
titleEn: "Cowwt uses copy-on-write to reduce Git worktree disk use"
titleZh: "cowwt 用写时复制减少多个 Git worktree 的磁盘占用"
type: "open-source"
version: "README and license verified 2026-12-28"
verified: "2026-12-28"
status: "current"
tested: false
project: "c8a27e1fefc6aecd966009bb7b1ed965b7889818f357f4248170a976f44d2391"
editorial: {"score": 72, "tier": "standard", "audience": "core"}
published: "2026-12-28T12:00:39+08:00"
sources: [{"title": "congwa/cowwt", "url": "https://github.com/congwa/cowwt"}]
---
<p lang="zh-CN">并行开多个 Git worktree 时，每个工作区都可能占用一份文件空间。<a href="https://github.com/congwa/cowwt">cowwt</a> 的作者尝试用写时复制减少这笔开销：相同数据由工作区共享，修改后才为变化的部分占用额外空间。这也让同时使用多个编程 Agent 的开发者有了一个值得了解的工作区方案。</p>

<p lang="en">Running several Git worktrees in parallel can mean allocating space for another set of files in each workspace. The author of <a href="https://github.com/congwa/cowwt">cowwt</a> uses copy-on-write to reduce that cost: workspaces share unchanged data, while changes take additional space. It is an approach developers running multiple coding agents may want to explore.</p>

<p lang="zh-CN">README 中作者报告的一个示例，将新增占用从约 157 MB 降至约 8 MB，并称创建速度更快、依赖和构建缓存也会一同就位。这是项目作者的示例，材料未给出足以推广结果的测试环境；本站也未运行验证。尝试前还需注意，项目采用 PolyForm Noncommercial 1.0.0 许可证，其许可范围限于非商业用途。</p>

<p lang="en">In one README example, the author reports reducing additional disk use from about 157 MB to about 8 MB, with faster creation and dependencies and build caches in place. That is the author's example; the supplied material does not describe enough of the test environment to generalize the result, and Codex Venture has not run it. The project uses the PolyForm Noncommercial 1.0.0 license, which permits noncommercial use.</p>
