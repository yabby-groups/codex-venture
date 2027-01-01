---
category: "open-source"
summaryEn: "LoopMaster offers portable stop rules for repeated agent actions and errors; its token-saving example is a simulation."
summaryZh: "LoopMaster 给重复操作和错误设置停止条件；其 token 节省示例来自模拟。"
tags: ["coding-agents", "automation", "open-source"]
titleEn: "Two stop rules for coding agents stuck in a loop"
titleZh: "编码代理陷入循环时，可以借用这两条停止规则"
editorial: {"score": 78, "tier": "standard", "audience": "core"}
published: "2027-01-01T20:00:16+08:00"
sources: [{"title": "Kairose-master/LoopMaster", "url": "https://github.com/Kairose-master/LoopMaster"}]
---
<p lang="zh-CN">当编码代理反复调用同一个工具却没有进展时，什么时候该停？<a href="https://github.com/Kairose-master/LoopMaster">LoopMaster</a> 的 README 给出一条具体规则：将工具、参数和观察结果规范化后生成指纹，连续三次匹配就以无进展为由停止；连续两次出现相同错误则转交给人处理。</p>

<p lang="en">When a coding agent keeps calling the same tool without making progress, when should it stop? The <a href="https://github.com/Kairose-master/LoopMaster">LoopMaster</a> README offers one concrete rule: normalize the tool, arguments and observation into a fingerprint, then stop after three consecutive matches. Two consecutive identical errors trigger a handoff to a person.</p>

<p lang="zh-CN">项目还提供可粘贴到代理指令或聊天首条消息中的提示词。作者强调，LoopMaster 提供建议，实际循环由宿主负责；README 中的 token 数字来自模拟，并不能证明真实任务会节省多少预算。</p>

<p lang="en">The project also provides prompts that can be pasted into an agent's instructions or the first message in a chat. Its author stresses that LoopMaster advises while the host runs the loop; the token figures in the README come from a simulation and do not establish savings on real tasks.</p>
