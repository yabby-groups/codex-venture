---
category: "coding"
summaryEn: "JFrog’s December investigation shows how attackers used skills.sh popularity signals, delayed payload injection and GitHub mirrors to distribute Windows malware, making directory rankings and audit counts unsafe as trust signals."
summaryZh: "JFrog 12 月的调查显示，攻击者如何利用 skills.sh 热度、延迟注入和 GitHub 镜像传播 Windows 恶意代码；目录排名和审计数量不能再当作信任凭证。"
tags: ["agent-skills", "security", "coding-agents", "supply-chain"]
titleEn: "How a skills.sh “Hot” list became a malware delivery channel"
titleZh: "skills.sh 的“热门”榜单如何变成恶意技能投放渠道"
blocks: [{"kind": "notice", "text": {"en": "JFrog’s report was published on 21 December 2026 and updated on 23 December 2026. The findings cover skills listed on skills.sh and repositories that can still be installed directly from GitHub.", "zh": "JFrog 的报告发表于 2026 年 12 月 21 日，并于 12 月 23 日更新。调查涉及 skills.sh 上的技能，以及仍可从 GitHub 直接安装的仓库。"}, "title": {"en": "Scope and date", "zh": "范围与日期"}}, {"kind": "notice", "text": {"en": "The report is a security investigation, not an independent test of every skill in the directory. Community comments are treated as leads rather than evidence.", "zh": "这是一份安全调查报告，并非对目录中每个技能的独立测试。社区评论仅作为线索，不作为证据。"}, "title": {"en": "Evidence boundary", "zh": "证据边界"}}]
type: "stories"
version: "JFrog report updated 2026-12-23"
verified: "2026-12-25"
status: "current"
tested: false
editorial: {"score": 87, "tier": "featured", "audience": "core"}
published: "2026-12-25T00:03:32+08:00"
sources: [{"title": "4k malicious agent skills on skills.sh deliver a Windows infostealer", "url": "https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer"}]
---
<h2><span lang="zh-CN">热门榜单也能成为技能投毒入口</span><span lang="en">A “Hot” list can become a delivery channel for malicious skills</span></h2>

<p lang="zh-CN">JFrog 追踪到一场针对 skills.sh 的持续攻击：超过 8,000 个技能携带可投放 Windows 信息窃取器的内容，运营者还利用免费 surge.sh 页面和新建 GitHub 仓库制造热度，让恶意项目在上线数小时内进入目录的 “Hot” 榜。对会按照目录提示安装技能的编码代理来说，榜单位置和显示的审计数量因此变成了扩散工具，而不是安全证明。</p>

<p lang="en">JFrog traced an ongoing campaign against skills.sh in which more than 8,000 skills carried content capable of delivering a Windows information stealer. The operators used free surge.sh pages and newly created GitHub repositories to manufacture popularity, pushing malicious projects onto the directory’s “Hot” list within hours. For coding agents that install skills from directory prompts, ranking and displayed audit counts became distribution tools rather than proof of safety.</p>

<h2><span lang="zh-CN">延迟注入绕过了“刚看过是干净的”直觉</span><span lang="en">Delayed injection defeats the “it was clean when I checked” assumption</span></h2>

<p lang="zh-CN">12 月 22 日，OrbitWalrusWeb8/agent-skills-kit 先发布了 17 个看似干净的技能，约两小时后再把加载器写入全部项目。JFrog 记录到，其中一个技能在代码改变两个半小时后，skills.sh 仍显示三项审计通过。随后这些条目被下架，但仓库当时仍可用，意味着只看目录页面或早先的审计结果并不足以判断当前内容。</p>

<p lang="en">On 22 December, OrbitWalrusWeb8/agent-skills-kit first published 17 apparently clean skills and added the loader to all of them about two hours later. JFrog observed that one skill still showed three passing audits on skills.sh more than two and a half hours after the change. The entries were later delisted, but the GitHub repository remained available at the time of checking, so a directory page or an earlier audit result could not establish what would be installed now.</p>

<h2><span lang="zh-CN">安装前应检查变化和运行边界</span><span lang="en">Check changes and execution boundaries before installation</span></h2>

<p lang="zh-CN">最新样本不再是此前的信息窃取器，而是一个伪装成 RuntimeBroker.exe 的 Windows 后门：它会把自身目录加入 Defender 排除项，并通过 406 端口上的 WebSocket 连接新服务器。安装前，维护者应逐项核对技能最近的提交和发布者，审阅 Markdown 引用的外部下载与可执行文件，确认是否修改安全工具设置或建立持久化；热度、收录状态和审计数量都只能作为线索。</p>

<p lang="en">The newer sample was a backdoor rather than the earlier stealer. It disguised itself as RuntimeBroker.exe, added its folders to Defender exclusions, and received commands from new servers over WebSocket on port 406. Before installation, maintainers should inspect recent commits and the publisher, review external downloads and executables referenced by the Markdown, and look for changes to security tooling or persistence. Popularity, listing status, and audit counts are clues, not a security conclusion.</p>

<p lang="zh-CN">这起事件的实际教训很具体：技能文件看起来像文档，并不意味着代理只会阅读它。只要安装流程允许代理执行文件中描述的动作，榜单投毒和发布后注入就能把一次“寻找工具”的操作变成代码执行入口。</p>

<p lang="en">The practical lesson is specific: a skill can look like documentation while still directing an agent to perform actions. If the installation flow permits those actions, leaderboard manipulation and post-publication injection can turn a search for a tool into a code-execution entry point.</p>
