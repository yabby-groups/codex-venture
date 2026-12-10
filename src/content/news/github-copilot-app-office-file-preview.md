---
category: "coding"
summaryEn: "The GitHub Copilot app can open Word, Excel, and PowerPoint files in public preview. Opening a shared file, editing it yourself, and asking Copilot to edit it depend on different permissions."
summaryZh: "GitHub Copilot app 公开预览 Word、Excel 和 PowerPoint 集成。打开共享文件、手动编辑和让 Copilot 代改，各有不同的权限和许可证要求。"
tags: ["github-copilot", "microsoft-365", "excel"]
titleEn: "What license lets GitHub Copilot edit your Excel workbook?"
titleZh: "让 GitHub Copilot 直接改 Excel，需要哪种许可证？"
blocks: [{"kind": "notice", "text": {"en": "GitHub enables the preview by default for Copilot for Individuals plans and disables it by default for Copilot for Business and Enterprise. If the feature is unavailable on a work plan, check your organization’s GitHub Copilot policy first.", "zh": "公开预览期间，Copilot 个人计划默认开启，Business 和 Enterprise 默认关闭。使用组织计划却看不到功能时，先查组织的 GitHub Copilot 策略。"}, "title": {"en": "Preview defaults by GitHub Copilot plan", "zh": "各计划的预览开关默认值"}}, {"columns": [{"en": "What you want to do", "zh": "你想做什么"}, {"en": "What to check", "zh": "需要查什么"}], "kind": "facts", "rows": [[{"en": "Open a OneDrive or SharePoint file in the canvas", "zh": "在画布中打开 OneDrive 或 SharePoint 文件"}, {"en": "The preview must be enabled, and your connected Microsoft 365 account needs access to the file.", "zh": "预览功能须已开启，连接的 Microsoft 365 账号须有权访问该文件。"}], [{"en": "Edit the file yourself in the canvas", "zh": "自己在画布中编辑"}, {"en": "Check that your Microsoft 365 account has permission to edit the file.", "zh": "检查 Microsoft 365 账号是否拥有该文件的编辑权限。"}], [{"en": "Ask Copilot to create a file or edit it directly", "zh": "让 Copilot 新建文件或直接代改"}, {"en": "You need a Microsoft 365 Copilot license. Microsoft 365 file permissions still apply.", "zh": "需要 Microsoft 365 Copilot 许可证，文件访问仍受 Microsoft 365 权限控制。"}]], "title": {"en": "Requirements for opening, editing, and asking Copilot to edit", "zh": "打开、手动编辑和让 Copilot 代改的条件"}}]
editorial: {"score": 76, "tier": "standard", "audience": "core"}
published: "2026-12-10T16:00:25+08:00"
sources: [{"title": "Work with Word, Excel and PowerPoint files in the GitHub Copilot app", "url": "https://blog.github.com/changelog/2026-12-09-create-and-edit-word-excel-and-powerpoint-files-in-the-github-copilot-app"}]
---
<p lang="zh-CN">GitHub 在 12 月 9 日宣布，GitHub Copilot app 开始公开预览 Word、Excel 和 PowerPoint 文件集成。在应用里登录 Microsoft 账号后，可以把 OneDrive 或 SharePoint 文件链接交给 Copilot，文件会在聊天旁的画布中打开。多人编辑同一份文件时，可以在画布里实时看到彼此的改动。</p>

<p lang="en">GitHub announced a public preview of Word, Excel, and PowerPoint integration in the GitHub Copilot app on December 9. Sign in with your Microsoft account and give Copilot a OneDrive or SharePoint link to open the file in a canvas beside the chat. When people edit the same file, their changes appear in real time.</p>

<p lang="zh-CN">如果你能手动修改 Excel 表格，却无法让 Copilot 直接改，先查连接的 Microsoft 365 账号有没有 Microsoft 365 Copilot 许可证。通过这个集成新建的文件会存入 OneDrive。</p>

<p lang="en">If you can edit an Excel workbook yourself but Copilot can’t make changes directly, check whether the connected Microsoft 365 account has a Microsoft 365 Copilot license. Files created through the integration are saved in OneDrive.</p>
