---
category: "coding"
summaryEn: "A copyable PR checklist records what changed in an agent tool’s actions, execution identity, reachable resources, and approval checks, including changes made through credentials alone."
summaryZh: "一份可复制到 PR 模板的清单，逐项记录 Agent 工具的动作、执行身份、可达资源和审批检查点。只换凭据的改动也能用同一份清单评审。"
tags: ["agent-security", "tool-registry", "code-review"]
titleEn: "How to spot when an agent tool gains write access in a PR"
titleZh: "工具名没变，怎么在 PR 里看出 Agent 多了写权限？"
blocks: [{"code": "## Agent 工具权限变更 / Agent tool permission changes\n\n为每个受影响的工具填写一份，对照部署前后。 / Fill this out for each affected tool. Compare before and after deployment.\n\n- 工具和变更位置 / Tool and where the change is made\n- 动作类型，读取、写入、执行或触发外部操作 / Action type (read, write, execute, or trigger an external action)\n  - 变更前 / Before\n  - 变更后 / After\n- 实际执行身份和凭据权限范围 / Execution identity and credential scope\n  - 变更前 / Before\n  - 变更后 / After\n- 实际可达资源与允许操作 / Resources reachable and operations allowed\n  - 变更前 / Before\n  - 变更后 / After\n- 需要审批的动作与执行审批检查的位置 / Actions requiring approval and where that approval is enforced\n  - 变更前 / Before\n  - 变更后 / After\n- 供评审核对的配置或代码位置 / Config or code references for review", "file": "", "kind": "code", "language": "text", "title": {"en": "Copy into your PR template", "zh": "可复制到 PR 模板"}}]
type: "workflows"
version: "Platform-independent PR review based on Dimitris Kyrkos’s 2026-11-23 article"
verified: "2026-11-29"
status: "current"
tested: false
editorial: {"score": 79, "tier": "standard", "audience": "core"}
published: "2026-11-29T00:02:21+08:00"
sources: [{"title": "Your agent's tool registry is an API. Stop reviewing it like config.", "url": "https://dev.to/cyclopt_dimitrisk/your-agents-tool-registry-is-an-api-stop-reviewing-it-like-config-40op"}]
---
<p lang="zh-CN">工具名没变，换一把凭据也可能让 Agent 从只读变成可写。Dimitris Kyrkos 用一个假设场景说明这个评审盲点。团队为让 Agent 开 PR，把只读 GitHub 凭据换成拥有完整仓库权限的凭据，而改动可以完全发生在路由文件之外。<a href="https://dev.to/cyclopt_dimitrisk/your-agents-tool-registry-is-an-api-stop-reviewing-it-like-config-40op">Kyrkos 的原文</a></p>

<p lang="en">A credential swap can turn a read-only agent tool into one that can write while its name stays the same. Dimitris Kyrkos illustrates the review gap with a hypothetical example. To let an agent open PRs, a team replaces a read-only GitHub credential with one that has full repository permissions. The change can happen entirely outside the route files. <a href="https://dev.to/cyclopt_dimitrisk/your-agents-tool-registry-is-an-api-stop-reviewing-it-like-config-40op">Kyrkos’s original article</a></p>

<p lang="zh-CN">把下方清单加到 PR 模板里，凭据或权限配置变化时也填写。评审时，把凭据授予的权限和工具实际开放的操作放在一起看。以 GitHub 为例，先确认调用以哪个身份执行，再从工具可选的仓库和操作入手，核对变更后实际能写到哪里。若某项写操作要求人工批准，沿调用路径找到执行前的审批检查，确认缺少批准时工具会拦下请求。</p>

<p lang="en">Add the checklist below to your PR template and use it for credential or permission changes too. Review the permissions granted by the credential alongside the operations the tool exposes. For GitHub, confirm which identity makes the call, then inspect the repositories and operations the tool accepts to see where writes will be possible after the change. If a write requires human approval, trace the call to the check that runs before execution and confirm it blocks the request when approval is missing.</p>

<p lang="zh-CN">这份模板把 Kyrkos 提出的四个评审问题改成变更前后对照，供维护工具注册表的团队使用。原文用假设场景说明问题，模板也没有针对特定平台做运行验证。</p>

<p lang="en">The template turns Kyrkos’s four review questions into a before-and-after record for teams that maintain tool registries. The source uses a hypothetical scenario, and the template has not been tested against a specific platform.</p>
