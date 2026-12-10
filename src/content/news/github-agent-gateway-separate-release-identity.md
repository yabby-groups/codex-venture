---
category: "open-source"
summaryEn: "GitHub Agent Gateway uses issues to request registered repository operations and a separate GitHub App to execute them. The original issue keeps the request and result together."
summaryZh: "GitHub Agent Gateway 让独立的 GitHub App 执行发布 Release 等已登记的仓库操作，并把结果写回发起请求的 Issue。"
tags: ["github", "github-actions", "github-apps", "agents"]
titleEn: "GitHub Agent Gateway Gives Release Publishing a Separate App Identity"
titleZh: "GitHub Agent Gateway 把发布 Release 交给独立的 GitHub App"
type: "open-source"
version: "Default Issue Inbox path documented as of 2026-12-10"
verified: "2026-12-11"
status: "current"
tested: false
project: "0dd0942f99a92ffc3021b13fb969e8244b154d38efcb0efc071ac544bb564643"
editorial: {"score": 66, "tier": "standard", "audience": "core"}
published: "2026-12-11T02:00:57+08:00"
sources: [{"title": "mojtaba-arvin/github-agent-gateway", "url": "https://github.com/mojtaba-arvin/github-agent-gateway"}]
---
<p lang="zh-CN">如果现有 GitHub 连接器无法发布 Release，Mojtaba Arvin 的 GitHub Agent Gateway 给出了单独授权的做法。助手在 Gateway 的派生仓库里开一条结构化 Issue，GitHub Actions 校验请求，再由安装好的 GitHub App 在目标仓库执行已登记的操作。结果会回写到原 Issue，发起者可以在同一处查看请求和结果。</p>

<p lang="en">If your GitHub connector can’t publish a release, Mojtaba Arvin’s GitHub Agent Gateway describes a way to give that operation a separate execution identity. The assistant opens a structured issue in a fork of the gateway. GitHub Actions validates the request, the installed GitHub App performs the registered operation on the target repository, and the result goes back to the original issue.</p>

<p lang="zh-CN">评估时可以先列出现有连接器缺少的操作，再挑出值得由独立 App 执行的动作，比如发布 Release 或整理标签。项目文档说明，默认的 Issue 收件路径在 GitHub Actions 上运行，可以省去常驻服务，但仍受 Actions 配额、套餐限制和计费规则约束。本文依据项目文档整理，未部署验证。<a href="https://github.com/mojtaba-arvin/github-agent-gateway">GitHub Agent Gateway 项目文档</a></p>

<p lang="en">Start by listing the operations your connector lacks, then decide which warrant a separate app identity, such as publishing releases or cleaning up labels. According to the project documentation, the default issue inbox runs on GitHub Actions without a server to keep running. Actions quotas, plan limits, and billing still apply. This write-up is based on the project documentation. We did not deploy the gateway. <a href="https://github.com/mojtaba-arvin/github-agent-gateway">GitHub Agent Gateway documentation</a></p>
