---
category: "agents"
summaryEn: "The on-device guardrail design caught 76.2% of violating trajectories in an offline test. Its intervention window gives mobile-agent teams a way to measure when a block happens."
summaryZh: "这项端侧护栏设计在离线测试中拦截了 76.2% 的违规轨迹。论文定义的拦截窗口也让团队可以单独衡量拦截发生在哪一步。"
tags: ["mobile-agents", "on-device", "guardrails"]
titleEn: "MobileGrail measures when a phone agent’s unsafe action can be stopped"
titleZh: "MobileGrail 把手机 Agent 的拦截时机纳入评估"
editorial: {"score": 78, "tier": "standard", "audience": "adjacent"}
published: "2026-11-29T15:45:31+08:00"
sources: [{"title": "MobileGrail: Learning Compact Guardrails for On-Device deployable Mobile GUI Agent Safety", "url": "https://arxiv.org/abs/2611.29847"}]
---
<p lang="zh-CN">MobileGrail 把手机 Agent 的安全检查设计为可在端侧运行的任务。它在多步操作间保留后续判断所需的授权和执行进度。作者给拦截设置了一个窗口，从首次超出用户授权的步骤开始，到违规实际发生的动作结束。<a href="https://arxiv.org/abs/2611.29847">论文摘要</a></p>

<p lang="en">MobileGrail is designed to run a mobile agent’s safety checks on the device. It carries forward the authorization and task progress needed for later decisions. The authors define an intervention window that starts with the first step outside the user’s authorization and ends with the action that commits the violation. <a href="https://arxiv.org/abs/2611.29847">Paper abstract</a></p>

<p lang="zh-CN">作者报告，基于 Qwen3.5-2B 的 MobileGrail 在离线 MobileVeto 基准上拦截了 76.2% 的违规轨迹。基准给违规轨迹配了正常操作作为对照。评估付款或消息流程时，可以分别记录违规拦截率、正常操作误拦率和触发拦截的步骤，再到目标手机上测实际延迟，核对哪些屏幕数据会离开设备。</p>

<p lang="en">The authors report that the Qwen3.5-2B version intercepted 76.2% of violating trajectories on the offline MobileVeto benchmark, which pairs each unsafe trajectory with a benign counterpart. When evaluating a payment or messaging workflow, track violations caught, legitimate actions blocked, and the step at which intervention occurs. Measure latency on the target phone and verify which screen data leaves the device.</p>
