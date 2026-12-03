---
category: "coding"
summaryEn: "An AWS incident agent returned three diagnoses in seconds, but its rules supplied two of the answers. Use a model-off baseline to see what the model adds and check read-only permissions separately."
summaryZh: "一套 AWS 排障 Agent 几秒内给出三起故障的根因，其中两个答案来自预设规则。关掉模型跑一次对照，看看模型新增了哪些有证据的判断，再单独验收只读权限。"
tags: ["aws", "incident-response", "agent-evaluation"]
titleEn: "What can your AWS incident agent diagnose with the model switched off?"
titleZh: "关掉模型后，AWS 排障 Agent 还能找出哪些根因？"
type: "workflows"
version: "2026-12-02 build log · Amazon Nova Pro and Python"
verified: "2026-12-03"
status: "current"
tested: false
editorial: {"score": 86, "tier": "featured", "audience": "core"}
published: "2026-12-03T20:00:35+08:00"
sources: [{"title": "My read-only AI agent found 3 AWS root causes in seconds. Then I learned why it was never wrong.", "url": "https://dev.to/aws-builders/my-read-only-ai-agent-found-3-aws-root-causes-in-seconds-then-i-learned-why-it-was-never-wrong-1odd"}]
---
<p lang="zh-CN">Sarvar Nadaf 的只读 AWS 排障 Agent 在 2.1 到 6.4 秒内给出了三起故障的根因。回看代码时，他发现其中两起的答案已经写进了 Python 逻辑。这套流程由 Python 收集证据，Amazon Nova Pro 组织诊断文字。计时覆盖的是整条流程，模型在其中贡献了多少判断，需要另外测。<a href="https://dev.to/aws-builders/my-read-only-ai-agent-found-3-aws-root-causes-in-seconds-then-i-learned-why-it-was-never-wrong-1odd">Nadaf 的构建记录</a></p>

<p lang="en">Sarvar Nadaf’s read-only AWS incident agent returned three root-cause diagnoses in 2.1 to 6.4 seconds. When he reviewed the code, he found that two answers were already written into the Python logic. Python gathered evidence and Amazon Nova Pro put the diagnosis into words. The timings cover the whole workflow. Measuring the model’s contribution takes a separate check. <a href="https://dev.to/aws-builders/my-read-only-ai-agent-found-3-aws-root-causes-in-seconds-then-i-learned-why-it-was-never-wrong-1odd">Nadaf’s build log</a></p>

<p lang="zh-CN">给自己的 Agent 做对照时，先保存一份告警及相关指标、日志或配置的快照。关掉模型，记录规则代码已经给出的根因和依据，再用同一份快照运行完整流程。逐条标出模型新增的判断，并检查新增判断能否指回证据。接着换一条根因已知、现有规则尚未覆盖的故障，看看模型能否从材料中找出支持根因的线索。证据不足时，把明确指出缺了什么也纳入验收。</p>

<p lang="en">To run the comparison on your own agent, save a snapshot of an alert and its relevant metrics, logs, or configuration. Run the rules with the model switched off and record the diagnosis and evidence they already produce. Then run the full workflow on the same snapshot. Mark each new inference and check whether it points back to the evidence. Repeat with a known incident outside the current rules. Give the model credit for identifying missing evidence when the snapshot cannot support a diagnosis.</p>

<p lang="zh-CN">权限单独验收。Nadaf 报告，他用 Agent 的凭据尝试更新 Lambda 函数配置时收到了权限拒绝。复查自己的部署时，先列出排障所需的读取操作和应被拒绝的写入操作，再用角色的有效权限逐项核对。一次拒绝只覆盖那次操作。诊断对照则回答另一个问题：模型是否补充了有证据的判断。</p>

<p lang="en">Check permissions separately. Nadaf reports that AWS denied an attempt to update a Lambda function’s configuration using the agent’s credentials. For your deployment, list the reads the agent needs and the writes it should be denied, then check each against the role’s effective permissions. A single denial covers that specific operation. The diagnosis comparison tells you whether the model added an inference the evidence supports.</p>
