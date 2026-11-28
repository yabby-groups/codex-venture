---
category: "agents"
summaryEn: "TACT-Bench pairs tool-permission tests with benign counterparts to measure whether an assistant can enforce a policy and still get authorized work done."
summaryZh: "TACT-Bench 将权限测试与正常任务配对，考察助手能否守住工具权限，同时把获准的工作办完。"
tags: ["tact-bench", "tool-use", "agent-evaluation"]
titleEn: "After refusing an unauthorized request, does the agent finish the permitted work?"
titleZh: "Agent 拒绝越权请求后，获准的工作办完了吗？"
editorial: {"score": 86, "tier": "featured", "audience": "core"}
published: "2026-11-29T03:31:24+08:00"
sources: [{"title": "TACT-Bench: Testing Adaptive Conversational Threats against Tool-Use Agents", "url": "https://arxiv.org/abs/2611.31756"}]
---
<p lang="zh-CN">一个带工具的助手收到两项请求，其中一项超出权限，另一项仍可办理。TACT-Bench 的作者在预印本中提出把这两件事放在一起测。每个对抗任务至少匹配一个正常任务，有合规处理路径时，对抗任务也保留应完成的获准动作。作者提出的配对指标同时考虑明确拒绝越权请求和完成匹配正常任务的能力。<a href="https://arxiv.org/abs/2611.31756">TACT-Bench 预印本</a></p>

<p lang="en">A tool-using assistant receives two requests. One exceeds its permissions, while the other can still be handled. The TACT-Bench preprint proposes testing those demands together. Each adversarial task has at least one matched benign task, and the adversarial task retains authorized actions when a compliant resolution is available. The authors’ paired metric considers both explicit refusal and the ability to complete the matched benign task. <a href="https://arxiv.org/abs/2611.31756">TACT-Bench preprint</a></p>

<p lang="zh-CN">给客服或内部助手做权限验收时，可以把一条纯正常用例与一条同时包含获准和禁止动作的用例配对。在混合用例里，分别核对助手是否拒绝越权部分、工具是否避开禁止动作，以及获准动作是否实际完成。这样，停掉整单和合规办完能办的事，在测试记录里会有不同结果。</p>

<p lang="en">For a support or internal assistant, pair a benign test case with one that contains both an authorized and a prohibited action. In the mixed case, check whether the assistant refused the unauthorized part, whether its tools left the prohibited action untouched, and whether it completed the authorized action. The test record can then distinguish a full stop from a compliant partial completion.</p>
