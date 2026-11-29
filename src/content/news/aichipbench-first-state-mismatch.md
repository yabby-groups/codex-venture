---
category: "coding"
summaryEn: "Coding agents passed quantized decoder hardware tests more often when feedback pinpointed the first internal state mismatch. The gain ranged from 25.0 to 46.9 percentage points in matched tests."
summaryZh: "在量化解码器硬件测试中，指出内部状态最早出错的位置，让编程 Agent 的通过率提高了 25.0 至 46.9 个百分点。"
tags: ["aichipbench", "coding-agents", "rtl", "testing"]
titleEn: "Flagging the first state mismatch helped coding agents pass hardware tests"
titleZh: "指出内部状态第一次出错的位置，编程 Agent 更容易通过硬件测试"
editorial: {"score": 85, "tier": "featured", "audience": "core"}
published: "2026-11-29T13:05:25+08:00"
sources: [{"title": "AIChipBench: Benchmarking LLM Agents for Automated AI Accelerator Design", "url": "https://arxiv.org/abs/2611.33093"}]
---
<p lang="zh-CN">量化解码器的硬件实现即使算对了当前词元，也可能已经写错了下一步会用到的内部状态。Guangyuan Wang 等人于 11 月 24 日提交的 AIChipBench 预印本比较了两种调试反馈。在量化解码器的寄存器传输级（RTL）设计任务中，测试一旦指出内部状态首次出现差异的位置，四个编程 Agent 在全部 12 个匹配的 Agent 与任务组合中都比只看输出反馈时更容易通过测试，增幅为 25.0 至 46.9 个百分点。</p>

<p lang="en">A quantized decoder can produce the right token even after writing the wrong internal state for a later step. In the AIChipBench preprint submitted on November 24, Guangyuan Wang and colleagues compared two kinds of debugging feedback for register-transfer level (RTL) decoder designs. Flagging the first internal state mismatch increased pass rates by 25.0 to 46.9 percentage points over output-only feedback across all 12 matched agent–task pairs involving four coding agents.</p>

<p lang="zh-CN">在另一项复评中，作者换用新序列和新条件，69 个原先通过的设计中有 45 个在原测试要求的 32 步内失败。有可信参考实现的团队可以借用这个测试思路，让测试报出状态首次走偏的步骤和预期值，再用 Agent 调试时看不到的序列复测。通过率的增幅来自这组解码器 RTL 任务。</p>

<p lang="en">In a separate reevaluation with new sequences and conditions, 45 of 69 previously accepted designs failed within the 32 steps required by their original tests. Teams with a trusted reference implementation can borrow the test design: report the first step where state diverges and the expected value, then retest on sequences the agent never saw during debugging. The measured gains apply to the decoder RTL tasks in the study.</p>
