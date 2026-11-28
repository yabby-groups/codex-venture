---
category: "agents"
summaryEn: "In a controlled study, model judges missed unsafe actions that left the final answer unchanged. Showing what the health record system returned helped them distinguish faulty runs from correct ones."
summaryZh: "受控实验中，只看最终答复的模型评审漏掉了未改变答复的危险操作。加入电子病历系统的实际返回后，评审更能区分正确和错误的轨迹。"
tags: ["clinical-ai", "evaluation", "electronic-health-records"]
titleEn: "A correct final answer can hide an unsafe action by a clinical agent"
titleZh: "一份正确的最终答复，可能藏着一次危险的病历操作"
editorial: {"score": 83, "tier": "standard", "audience": "vertical"}
published: "2026-11-29T03:15:34+08:00"
sources: [{"title": "Can LLM Judges Catch Unsafe Clinical Actions? A Fault-Injection Study", "url": "https://arxiv.org/abs/2611.33012"}]
---
<p lang="zh-CN">两条电子病历 Agent 的操作轨迹可以给出同一份最终答复，其中一条却含有危险操作。在 MedAgentBench 的受控实验中，只看最终答复的模型评审无法区分这类错误，还把 56% 的正确轨迹标为有问题。</p>

<p lang="en">Two electronic health record agent runs can produce the same final answer even when one contains an unsafe action. In a controlled MedAgentBench experiment, model judges shown only the final answer could not distinguish errors that left it unchanged. They also flagged 56% of correct trajectories.</p>

<p lang="zh-CN">作者把 416 条含受控错误的轨迹逐一与正确版本配对，覆盖八类错误，并用六个开放权重模型做评审。加入电子病历系统实际返回的信息后，评审更能区分错误轨迹和正确轨迹。医疗 AI 质量团队可以用最终答复相同的配对样本，检查把系统返回纳入评审输入后，辨别能力是否改善。这项研究的结果来自模拟基准。<a href="https://arxiv.org/abs/2611.33012">arXiv 预印本</a></p>

<p lang="en">The authors paired 416 trajectories containing controlled errors with their correct counterparts. They covered eight error categories and used six open-weight models as judges. Including the responses returned by the health record system helped judges tell faulty runs from correct ones. Clinical AI quality teams can use pairs with identical final answers to check whether including system responses improves their own judges’ ability to tell the runs apart. The study’s results come from a simulated benchmark. <a href="https://arxiv.org/abs/2611.33012">arXiv preprint</a></p>
