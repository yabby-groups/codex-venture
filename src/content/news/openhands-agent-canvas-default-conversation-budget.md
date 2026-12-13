---
category: "agents"
summaryEn: "OpenHands v1.54.0 adds a default dollar budget for new conversations in self-hosted Agent Canvas. The Usage tab shows running costs and a budget bar when a budget is set."
summaryZh: "自托管 Agent Canvas 的用户现在可以给新会话预设美元预算，并在 Usage 标签页查看累计费用和预算进度。"
tags: ["openhands", "agent-canvas"]
titleEn: "OpenHands adds a default dollar budget for new Agent Canvas conversations"
titleZh: "OpenHands 为 Agent Canvas 新会话加入默认美元预算"
editorial: {"score": 69, "tier": "standard", "audience": "core"}
published: "2026-12-13T12:00:22+08:00"
sources: [{"title": "v1.54.0", "url": "https://github.com/OpenHands/OpenHands/releases/tag/v1.54.0"}, {"title": "Targeted research", "url": "https://github.com/OpenHands/OpenHands/pull/19741"}]
---
<p lang="zh-CN">在 OpenHands 12 月 12 日发布的 v1.54.0 中，自托管 Agent Canvas 用户可以打开 Settings → Conversation limits，在 Default budget per conversation（USD）里为新会话设定默认美元预算。此前，从 Canvas 界面发起的会话默认最多运行 500 次迭代。新版也把已有的 Max Iterations 设置放到了同一页。<a href="https://github.com/OpenHands/OpenHands/releases/tag/v1.54.0">版本记录</a> · <a href="https://github.com/OpenHands/OpenHands/pull/19741">@neubig 的合并请求</a></p>

<p lang="en">OpenHands v1.54.0, released December 12, lets self-hosted Agent Canvas users set a dollar budget for new conversations under Settings → Conversation limits → Default budget per conversation (USD). Conversations started from the Canvas UI previously had a default limit of 500 iterations. The new page also exposes the existing Max Iterations setting. <a href="https://github.com/OpenHands/OpenHands/releases/tag/v1.54.0">Release notes</a> · <a href="https://github.com/OpenHands/OpenHands/pull/19741">Merged PR by @neubig</a></p>

<p lang="zh-CN">迭代上限管 Agent 可以跑多少轮，美元预算针对会话费用。运行时可以在 Usage 标签页查看累计费用。按合并请求的说明，会话设有预算时，Usage 还会显示预算进度条。现有记录确认了新会话的默认预算设置，触及预算时的具体行为，以及已有会话和 ACP 会话是否继承该默认值，仍待确认。</p>

<p lang="en">The iteration limit controls how many cycles the agent can run. The dollar budget applies to conversation costs. Open the Usage tab during a run to see the accumulated cost. According to the merged PR, the tab also shows a budget bar when a conversation has a budget. The available records confirm the default for new conversations. What happens at the threshold and whether existing or ACP conversations inherit the default remain unverified.</p>
