---
category: "open-source"
summaryEn: "A self-hosted finance dashboard offers synthetic demo data and describes an assistant workflow for proposing and previewing transaction categories."
summaryZh: "这个自托管财务工具用合成数据提供演示，并描述了让助手提出交易分类、预览修改的工作流。"
tags: ["personal-finance", "self-hosted", "open-source"]
titleEn: "Try assistant-aided transaction categorization with synthetic data"
titleZh: "先用假数据试交易分类：一个自托管财务工具的助手工作流"
type: "open-source"
version: "README snapshot verified 2026-12-31"
verified: "2027-01-01"
status: "current"
tested: false
project: "46f6595e83924ce1eeb27fbcec56d6c77d2fe2388fdc832323d307a627265ff3"
editorial: {"score": 69, "tier": "standard", "audience": "core"}
published: "2027-01-01T02:00:09+08:00"
sources: [{"title": "dustinhess/personal-finance", "url": "https://github.com/dustinhess/personal-finance"}]
---
<p lang="zh-CN">想试试让助手整理交易分类，又不想一开始就接入真实账户？<a href="https://github.com/dustinhess/personal-finance">Personal Finance</a> 的 README 称，这个自托管工具启动时会提供合成演示数据；其示例工作流让助手按商户提出分类并预览修改，供用户检查。</p>

<p lang="en">Want to explore assistant-aided transaction categorization before connecting real accounts? The <a href="https://github.com/dustinhess/personal-finance">Personal Finance</a> README says the self-hosted tool starts with synthetic demo data. Its example workflow has an assistant propose categories by merchant and preview changes for the user to review.</p>

<p lang="zh-CN">项目称，助手通过 MCP 访问的功能默认关闭；真实数据可通过手动账户或账单文件导入，也可使用 README 所列约每月 1.50 美元的 SimpleFIN Bridge 连接银行。应用不能转移资金。数据保存在用户控制的卷中的 SQLite 文件里。以上依据项目文档，本站未运行验证；代码采用 MIT 许可。</p>

<p lang="en">The project says assistant access through MCP is off by default. Users can add manual accounts or import statement files; the README also lists SimpleFIN Bridge for bank connections at about $1.50 per month. The app cannot move money, and stores data in a SQLite file on a user-controlled volume. These details come from the project documentation and have not been tested by our editors; the code is MIT-licensed.</p>
