---
category: "models"
summaryEn: "Obscurify describes how its web and Android chats use blind-signed vouchers to separate an account debit from the credential redeemed for a session."
summaryZh: "Obscurify 公开了网页和 Android 聊天的付费设计。账户先扣款，单次会话再兑付盲签凭证，两个动作不再共用账户密钥。"
tags: ["obscurify", "privacy", "blind-signatures"]
titleEn: "How Obscurify pays for separate chats from one account"
titleZh: "同一个账户付款，Obscurify 怎样给每次聊天换一张凭证？"
type: "insights"
version: "Web and Android signed-in chat, December 4, 2026 product update"
verified: "2026-12-13"
status: "current"
tested: false
editorial: {"score": 77, "tier": "standard", "audience": "core"}
published: "2026-12-13T16:04:36+08:00"
sources: [{"title": "Unlinkable inference: paying per chat with blind-signed vouchers", "url": "https://obscurify.ai/blog/unlinkable_inference"}]
---
<p lang="zh-CN">在 Obscurify 旧有的付费方式下，即使注册不用姓名或邮箱，同一个账户密钥仍会把聊租约和聊健康的两段对话串起来。Obscurify 在 11 月 15 日的产品说明中称，网页和 Android 用户登录后，聊天默认改用各自的预付会话凭证，每段会话用一个随机秘密值标识。<a href="https://obscurify.ai/blog/unlinkable_inference">Obscurify 产品说明</a></p>

<p lang="en">Under Obscurify’s old payment design, a chat about a lease and a chat about health shared an account key even if the user had signed up without a name or email address. In a November 15 write-up, Obscurify says signed-in users on the web and Android now use prepaid session vouchers by default, with each chat identified by its own random secret. <a href="https://obscurify.ai/blog/unlinkable_inference">Obscurify’s product write-up</a></p>

<p lang="zh-CN">应用先生成券并遮住券面，再请服务方签名，同时从账户扣款。应用拿到签名后去掉遮蔽，之后聊天消费时就能兑付这张券。这就是盲签。按 Obscurify 的设计，服务方可以验签确认会话已付费，但无法从兑付的券面认出是哪次账户扣款。12 月 4 日的更新说明写明，私密聊天每次从账户拨款 1 美元到钱包。<a href="https://obscurify.ai/blog/unlinkable_inference">付款机制与更新说明</a></p>

<p lang="en">The app generates a voucher and hides its details before asking Obscurify to sign it and debit the account. The app then removes the blinding and can redeem the signed voucher to pay for a chat. In Obscurify’s design, the signature lets the service verify payment without using the redeemed voucher to identify which account debit funded it. The December 4 update says private chats draw funds into the wallet in $1 increments. <a href="https://obscurify.ai/blog/unlinkable_inference">Payment design and update</a></p>

<p lang="zh-CN">比较聊天服务时，可以把付款、内容和上游日志分开问。服务方能否用付款凭证把两段对话关联到同一个账户？聊天内容存在哪里？实际运行模型的上游服务会留下哪些日志？Obscurify 的文章和它链接的开源实现给出了第一个问题的设计线索，后两个问题需要各自查证。<a href="https://obscurify.ai/blog/unlinkable_inference">原文与实现入口</a></p>

<p lang="en">When comparing chat services, ask three distinct questions. Can the payment credential link two conversations to one account? Where is chat content stored? What does the upstream model provider log? Obscurify’s write-up and the open-source implementation it links describe the design for the first question. The other two need their own evidence. <a href="https://obscurify.ai/blog/unlinkable_inference">Write-up and implementation link</a></p>
