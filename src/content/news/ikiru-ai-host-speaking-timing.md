---
category: "agents"
summaryEn: "Zeikar’s local VTuber prototype gives a ten-minute English-language show its own logic for opening, replying to chat, filling silence, and signing off."
summaryZh: "Zeikar 的本地虚拟主播原型用一档十分钟的英语节目，把开场、接话、冷场和收尾变成四种发言时机。"
tags: ["vtuber", "voice-agents", "interaction-design"]
titleEn: "Four moments for an AI host to speak in ikiru’s ten-minute show"
titleZh: "AI 主播什么时候该开口？ikiru 用十分钟节目做原型"
editorial: {"score": 71, "tier": "standard", "audience": "core"}
published: "2026-12-13T18:00:15+08:00"
sources: [{"title": "zeikar/ikiru", "url": "https://github.com/zeikar/ikiru"}]
---
<p lang="zh-CN">观众发来一条消息，AI 主播什么时候接话？没人说话时，又该什么时候主动开口？Zeikar 的 ikiru 用一档十分钟的英语节目来做这个原型。按项目文档，Charivo 提供语音、角色和对话，Iki 负责绘制角色，ikiru 决定何时发言。节目包含开场、回应聊天、填补冷场和道别，也可以聊话题或玩扫雷。<a href="https://github.com/zeikar/ikiru">项目文档</a></p>

<p lang="en">When should an AI host answer a chat message, and when should it break the silence? Zeikar’s ikiru explores those timing decisions in a ten-minute English-language show. According to the README, Charivo supplies the voice, character, and conversation, Iki draws the character, and ikiru decides when to speak. The host opens the show, answers chat, fills quiet moments, and signs off. She can also talk through a topic or play Minesweeper. <a href="https://github.com/zeikar/ikiru">Project documentation</a></p>

<p lang="zh-CN">做实时语音角色时，可以借用这个分工，先把开场、接话、冷场和收尾当作四种发言时机，再决定何时让模型生成一句台词。Zeikar 说明项目目前只在本机运行，YouTube 直播是后续方向，截图里的台词则是预写的占位内容。本文依据项目文档，未运行节目。</p>

<p lang="en">If you’re prototyping a voice character, you can borrow that split by treating the opening, chat replies, quiet stretches, and sign-off as four separate decisions about when to generate a line. Zeikar says ikiru currently runs locally, with a live YouTube channel as a future goal. The lines in the screenshots are scripted placeholders. This account is based on the README, without a run of the show.</p>
