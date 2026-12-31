---
category: "open-source"
summaryEn: "A local memory project puts extracted details up for approval, while recalled entries and background extraction still reach the active model."
summaryZh: "这个本地记忆项目让用户先确认新线索，同时说明召回内容和后台提炼仍会交给当前模型。"
tags: ["ai-memory", "privacy", "open-source"]
titleEn: "A local AI notebook asks before saving new memories"
titleZh: "给 AI 的本地小本本：新记忆先由人确认"
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2027-01-01T04:01:00+08:00"
sources: [{"title": "Mayse27/personal-ai-memory", "url": "https://github.com/Mayse27/personal-ai-memory"}]
---
<p lang="zh-CN"><a href="https://github.com/Mayse27/personal-ai-memory">Personal AI 小本本</a>给 AI 对话加了一道记忆确认：项目 README 说，助手从对话中提炼的新线索先进入待确认区，经用户同意后才写入记忆。它支持 DSH 对话客户端，可在对话前召回相关的工作经验、项目取舍和近期进展。</p>

<p lang="en"><a href="https://github.com/Mayse27/personal-ai-memory">Personal AI 小本本</a> adds a confirmation step to AI memory: according to its README, details extracted from conversations go into a review queue and are saved only after the user approves them. It supports the DSH chat client, where it can recall relevant work experience, project decisions and recent progress before a conversation.</p>

<p lang="zh-CN">本地保存不意味着内容不会发给模型。作者称，记忆库在本机加密保存、检索也在本机运行，但召回的条目会交给当前模型作为上下文；默认开启的后台提炼还会把最新一轮对话交给模型处理，每轮多一次请求，可能产生费用。提炼和对话内提醒均可在设置中关闭。项目采用 MIT 许可证；这些功能描述来自项目文档，尚无运行测试记录。</p>

<p lang="en">Local storage does not keep every detail from the model. The author says the memory database is encrypted and searched on the device, but recalled entries are sent to the current model as context. Background extraction, enabled by default, also sends the latest conversation turn to the model and adds a request per turn that may incur charges. Extraction and in-chat reminders can both be disabled in settings. The project is MIT licensed; these descriptions come from its documentation, and no test run was provided.</p>
