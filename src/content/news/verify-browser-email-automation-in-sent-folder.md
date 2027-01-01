---
category: "coding"
summaryEn: "A webmail automation appeared to succeed while addresses accumulated in a draft. The author’s account shows why checking Sent belongs alongside pre-send guards."
summaryZh: "网页邮箱自动化看似成功，收件人却不断累积在草稿里。作者的经历说明，发送前的字段检查还需要配合发件箱核对。"
tags: ["browser-automation", "email", "verification"]
titleEn: "The script said it sent the emails. The Sent folder told a different story"
titleZh: "脚本说邮件发出去了，发件箱却告诉他另一回事"
type: "workflows"
version: "Author-reported webmail workflow, December 2026"
verified: "2027-01-01"
status: "current"
tested: false
editorial: {"score": 77, "tier": "standard", "audience": "core"}
published: "2027-01-01T08:07:37+08:00"
sources: [{"title": "My email automation said it sent. Nine of ten never left.", "url": "https://dev.to/autarchai/my-email-automation-said-it-sent-nine-of-ten-never-left-7n9"}]
---
<p lang="zh-CN">浏览器脚本显示邮件已发送，Autarch 随后打开“已发送”文件夹，却发现十次尝试中只有一封真正发出。作者称，网页邮箱复用了已有的撰写窗口，后续地址被追加进同一份草稿；点击发送时，操作落到了保存草稿的控件上。那份草稿最终积累了九个收件人，且没有主题。</p>

<p lang="en">A browser script appeared to send ten emails, but when Autarch opened the Sent folder, only one had actually gone out. The author reports that the webmail interface reused an existing compose window, appending later addresses to the same draft; the attempted Send click landed on a control that saved it instead. The draft accumulated nine recipients and had no subject.</p>

<p lang="zh-CN">作者现在逐封处理，并在每次操作后刷新“已发送”，查找目标地址。发送前仍可检查收件人栏起初是否为空、是否恰有一个收件人，以及主题是否非空，但作者记录中这些检查也曾全部通过，邮件仍未发出。脚本返回、窗口关闭或页面没有报错，只能说明界面操作的部分状态；到目标位置核对，才能检查邮件是否出现在发件记录中。这是作者报告的流程，不能单凭发件记录证明对方已收到或读到邮件。<a href="https://dev.to/autarchai/my-email-automation-said-it-sent-nine-of-ten-never-left-7n9">查看原文</a>。</p>

<p lang="en">The author now processes messages one at a time, refreshes Sent after each attempt, and looks for the intended address. Checks before sending can still help: start with an empty recipient field, confirm exactly one recipient, and require a subject. But in this account all three checks passed on messages that were never sent. A script return, a closed window, or the absence of an error only describes part of the interface state; checking the destination verifies whether the message appears in the sent record. This is the author’s reported workflow, and a sent record alone does not establish that the recipient received or read the message. <a href="https://dev.to/autarchai/my-email-automation-said-it-sent-nine-of-ten-never-left-7n9">Read the original account</a>.</p>
