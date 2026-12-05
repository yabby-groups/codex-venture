---
category: "agents"
summaryEn: "LangChain Core 1.9.0 gives new messages IDs by default. A copy keeps the original ID, so adding it to LangGraph can overwrite an existing entry."
summaryZh: "LangChain Core 1.9.0 默认给新消息分配 ID。副本沿用原 ID，加入 LangGraph 时可能覆盖原条目。"
tags: ["langchain", "langgraph", "message-state"]
titleEn: "Why a copied message can replace the original in LangGraph"
titleZh: "升级 LangChain Core 1.9.0 后，消息副本为何会覆盖原条目？"
editorial: {"score": 83, "tier": "standard", "audience": "core"}
published: "2026-12-05T14:00:20+08:00"
sources: [{"title": "langchain-core==1.9.0", "url": "https://github.com/langchain-ai/langchain/releases/tag/langchain-core%3D%3D1.9.0"}]
---
<p lang="zh-CN">升级到 2026 年 12 月 3 日发布的 langchain-core 1.9.0 后，先创建一条 <code>HumanMessage</code>，再用 <code>model_copy()</code> 复制并修改文本。如果原消息已在 LangGraph 的消息列表里，用 <code>add_messages</code> 加入副本会替换原条目，列表长度保持不变。根据发布说明，新建的 <code>BaseMessage</code> 默认获得一个以 <code>lc_</code> 开头的 ID，复制时会保留它，而 <code>add_messages</code> 按 ID 匹配已有条目。</p>

<p lang="en">After upgrading to langchain-core 1.9.0, released December 3, 2026, create a <code>HumanMessage</code>, copy it with <code>model_copy()</code>, and change the text. If the original is already in a LangGraph message list, passing the copy to <code>add_messages</code> replaces that entry and leaves the list the same length. According to the release notes, a new <code>BaseMessage</code> gets an ID prefixed with <code>lc_</code> by default. The copy keeps that ID, and <code>add_messages</code> matches existing entries by ID.</p>

<p lang="zh-CN">要编辑原条目就保留 ID。要追加一条独立消息，可以用 <code>model_copy(update={"id": None})</code> 清除副本的 ID，再交给 <code>add_messages</code>。升级时也值得检查序列化快照和断言 <code>msg.id is None</code> 的测试，新建消息的 <code>model_dump()</code> 结果现在会带上自动生成的 ID。从存档载入的消息沿用原有的 ID 状态。<a href="https://github.com/langchain-ai/langchain/releases/tag/langchain-core%3D%3D1.9.0">langchain-core 1.9.0 发布说明</a></p>

<p lang="en">Keep the ID when editing an existing entry. To append a separate message, clear the copy’s ID with <code>model_copy(update={"id": None})</code> before passing it to <code>add_messages</code>. Check serialization snapshots and tests that assert <code>msg.id is None</code> during the upgrade. The <code>model_dump()</code> output for a newly created message now includes its generated ID. Messages loaded from storage keep their saved ID state. <a href="https://github.com/langchain-ai/langchain/releases/tag/langchain-core%3D%3D1.9.0">langchain-core 1.9.0 release notes</a></p>
