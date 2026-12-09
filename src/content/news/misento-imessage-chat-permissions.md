---
category: "agents"
summaryEn: "Misento connects an assistant to selected iPhone chats without a Mac. Before subscribing, check what gets uploaded and which conversations the assistant can reply to."
summaryZh: "Misento 无需 Mac 就能把选中的 iPhone 会话接给助手。订阅前可以先看清哪些数据会上传，以及助手能在哪些会话里回复。"
tags: ["misento", "imessage", "mcp", "privacy"]
titleEn: "What Misento shares when you ask AI to find plans in a group chat"
titleZh: "让 AI 从 iMessage 群聊里找聚餐时间，Misento 会共享什么？"
type: "insights"
version: "Misento Max · iOS 26+ · sending requires iOS 26.4+"
verified: "2026-12-10"
status: "current"
tested: false
editorial: {"score": 84, "tier": "standard", "audience": "core"}
published: "2026-12-10T00:03:37+08:00"
sources: [{"title": "Show HN: Connect AI agents to iMessage from your iPhone, no Mac needed", "url": "https://misento.app/agents"}]
---
<p lang="zh-CN">想让 ChatGPT 或 Claude 从 iPhone 群聊里找出聚餐时间，Misento 的授权单位是整条会话。你可以只选约饭的群，但助手能读取这条共享会话的名称、消息、表情回应，以及每条消息的发送者和时间。照片、视频和文件不在读取范围内。如果地址只出现在一张截图里，助手就读不到。</p>

<p lang="en">Ask ChatGPT or Claude to find dinner plans in an iPhone group chat, and Misento grants access one conversation at a time. You can share just the dinner chat, which gives the assistant access to its name, messages, reactions, and who sent each message and when. Photos, videos, and files are outside that scope, so an address that appears only in a screenshot is inaccessible.</p>

<p lang="zh-CN">连接时，在助手里添加 Misento 的 MCP 自定义连接器，再回到 iPhone 选会话并批准。这个流程无需 Mac，需要 iOS 26 或更新版本以及 Misento Max。使用网页版 ChatGPT 时，还需要 Plus 或更高方案。Misento 表示，iPhone 会先加密选中的会话再上传，数据只能在其运行的 AWS Nitro Enclave 隔离环境内解密。这是厂商对数据处理方式的说明，本文未运行应用或验证该实现。</p>

<p lang="en">To connect, add Misento as a custom MCP connector in the assistant, then choose and approve the chats on your iPhone. The setup runs without a Mac and requires iOS 26 or later and Misento Max. ChatGPT on the web also requires Plus or higher. Misento says the iPhone encrypts selected conversations before upload and that the data can be decrypted only inside the AWS Nitro Enclave it operates. That account comes from the vendor’s documentation. We did not run the app or verify the implementation.</p>

<p lang="zh-CN">如果还想让助手在群里回复，发送功能要求 iOS 26.4 或更新版本。助手只能向已经共享的会话发消息，无法发起新会话。默认每条待发消息都要你批准，也可以改为自动发送。助手发出的消息会出现在近期活动记录中。<a href="https://misento.app/agents">Misento 官方说明</a></p>

<p lang="en">If you also want the assistant to reply to the group, sending requires iOS 26.4 or later. It can message only conversations you have already shared. Each outgoing message waits for your approval by default, with an option to send automatically. Messages the assistant sends appear in Recent Activity. <a href="https://misento.app/agents">Misento’s official documentation</a></p>
