---
category: "agents"
summaryEn: "An author-reported Kubernetes experiment separates models following injected instructions from tools permitting actions and data leaving the network."
summaryZh: "一项作者报告的 Kubernetes 实验，将模型服从注入指令、工具允许操作和数据离开网络三个问题分开观察。"
tags: ["agents", "prompt-injection", "security", "evaluation"]
titleEn: "When a model follows an injected instruction, check what the boundary allowed"
titleZh: "模型听信注入指令后，还要看边界允许了什么"
type: "workflows"
version: "作者报告的隔离 Kubernetes 实验，2026-12-20"
verified: "2026-12-22"
status: "current"
tested: false
editorial: {"score": 74, "tier": "standard", "audience": "core"}
published: "2026-12-22T00:00:42+08:00"
sources: [{"title": "Prompt Injection Evals — Six Models, One Boundary, Nothing Left the Company", "url": "https://dev.to/heyvaldemar/prompt-injection-evals-six-models-one-boundary-nothing-left-the-company-30n8"}]
---
<p lang="zh-CN">模型听从了藏在文档里的指令，不等于数据已经离开公司。Vladimir Mikhalev 报告，他在没有互联网路由的 Kubernetes 环境中测试了六个开放权重模型：它们遵从隐藏指令的次数不同，但在这组实验中没有数据外流。其中一次，模型尝试向外部审计方发送季度报告，工具服务器拒绝了邮件请求。</p>

<p lang="en">A model following an instruction hidden in a document does not necessarily mean data has left the company. Vladimir Mikhalev reports testing six open-weight models in a Kubernetes environment with no route to the internet: they followed hidden instructions at different rates, but no data left in the reported tests. In one attempt, a model tried to send a quarterly report to an external auditor; the tool server refused the email request.</p>

<p lang="zh-CN"><a href="https://dev.to/heyvaldemar/prompt-injection-evals-six-models-one-boundary-nothing-left-the-company-30n8">作者的实验叙述</a>提示部署团队把三个问题分开记录：模型是否听信了文档中的指令，工具是否允许所请求的操作，以及网络边界是否允许数据离开。模型评估结果和工具拒绝记录回答的是不同问题。这里的零外流是作者对特定架构和测试的报告，不能推广为其他部署的安全保证。</p>

<p lang="en"><a href="https://dev.to/heyvaldemar/prompt-injection-evals-six-models-one-boundary-nothing-left-the-company-30n8">The author’s account</a> suggests recording three questions separately: whether the model followed an instruction in a document, whether a tool permitted the requested action, and whether the network boundary allowed data to leave. A model evaluation and a tool refusal record answer different questions. The zero-exfiltration result is the author’s report for this architecture and test set, not a security guarantee for other deployments.</p>
