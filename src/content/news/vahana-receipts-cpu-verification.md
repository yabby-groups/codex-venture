---
category: "coding"
summaryEn: "Save a Vahana generation as a JSON receipt, then hand it off with the matching weights for a pass-or-fail check on another machine’s CPU."
summaryZh: "用 Vahana 保存一份 JSON 生成回执，接收方拿到相同权重后，就能在另一台机器的 CPU 上检查运行结果能否逐位复现。"
tags: ["vahana", "reproducibility", "local-inference"]
titleEn: "Replay a Vahana generation on another machine with a JSON receipt"
titleZh: "把本地生成交给另一台机器复验，只需留好回执和权重"
blocks: [{"kind": "notice", "text": {"en": "Commands are from Vahana’s December 5 documentation post and assume Vahana and the matching weights are already available. Codex Venture did not run the cross-machine check.", "zh": "命令来自 Vahana 12 月 5 日的说明，前提是两端已有 Vahana 和对应权重。本站未执行跨机器验证。"}, "title": {"en": "Prerequisites and test scope", "zh": "运行前提与验证范围"}}, {"code": "vahana run models/OLMoE-1B-7B-0924 --prompt \"The capital of France is\" --max-tokens 16 --receipt answer.json\nvahana verify answer.json --model models/OLMoE-1B-7B-0924 --device cpu", "file": "", "kind": "code", "language": "bash", "title": {"en": "Write a receipt, then verify it on CPU", "zh": "生成回执，再用 CPU 验证"}}]
type: "tutorials"
version: "Vahana receipt CLI as documented December 5, 2026"
verified: "2026-12-05"
status: "current"
tested: false
editorial: {"score": 77, "tier": "standard", "audience": "core"}
published: "2026-12-05T20:02:16+08:00"
sources: [{"title": "Receipts: verify an LLM's answer on a different machine, bit for bit", "url": "https://dev.to/vahana/receipts-verify-an-llms-answer-on-a-different-machine-bit-for-bit-g3a"}]
---
<p lang="zh-CN">把一次本地生成交给同事复验时，可以在 Vahana 的生成命令里加上 <code>--receipt answer.json</code>。Vahana 的公开说明用 OLMoE 做示例。生成端保存 JSON 回执，接收端拿到回执和同一份模型权重后，用 <code>vahana verify</code> 在 CPU 上核对。两条命令依次在生成端和接收端执行，模型路径按各自机器上的位置填写。</p>

<p lang="en">To hand a local generation to a teammate for replay, add <code>--receipt answer.json</code> to the Vahana run. Vahana’s public documentation uses OLMoE as its example. The sender saves the JSON receipt, and the recipient uses <code>vahana verify</code> with the receipt and the same model weights to check it on CPU. Run the first command on the generating machine and the second on the receiving machine, using the local model path on each.</p>

<p lang="zh-CN">按 Vahana 的说明，验证会返回 <code>PASS</code> 或 <code>FAIL</code>，比较采用逐位一致的标准，依赖 Vahana 的确定性推理实现。交接回归样本时，把回执和能定位同一份权重的记录一并保存。<code>PASS</code> 回答的是这次运行能否按回执复现，生成内容的事实准确性需要另行检查。<a href="https://dev.to/vahana/receipts-verify-an-llms-answer-on-a-different-machine-bit-for-bit-g3a">Vahana 回执说明</a></p>

<p lang="en">Vahana’s documentation says verification returns <code>PASS</code> or <code>FAIL</code>. It checks for an exact bitwise match using Vahana’s deterministic inference implementation. For a regression handoff, keep the receipt with a reference that identifies the exact weights. A <code>PASS</code> answers whether the run can be reproduced from the receipt. Factual accuracy requires a separate check. <a href="https://dev.to/vahana/receipts-verify-an-llms-answer-on-a-different-machine-bit-for-bit-g3a">Vahana receipt documentation</a></p>
