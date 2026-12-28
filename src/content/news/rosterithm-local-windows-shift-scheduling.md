---
category: "open-source"
summaryEn: "Rosterithm combines plain-language or manual input with a constraint solver, but its grid has limits that matter for shift planning."
summaryZh: "Rosterithm 把自然语言或手工输入与约束求解结合起来，但排班网格的时段限制值得先看清。"
tags: ["rosterithm", "scheduling", "local-first", "windows"]
titleEn: "Rosterithm pairs local shift planning with a constraint solver"
titleZh: "Rosterithm 用本地桌面工具和约束求解器安排班次"
editorial: {"score": 59, "tier": "standard", "audience": "adjacent"}
published: "2026-12-28T08:00:14+08:00"
sources: [{"title": "yegor-pelykh/Rosterithm", "url": "https://github.com/yegor-pelykh/Rosterithm"}]
---
<p lang="zh-CN">给小团队排班时，可以先用自然语言描述月份需求，也可以手工填写规则，再让求解器计算班次。<a href="https://github.com/yegor-pelykh/Rosterithm">Rosterithm</a> 的 README 将这个过程放在一个本地 Windows 桌面应用中：计算完成后，用户可在网格里检查、修改和批准排班。</p>

<p lang="en">Small teams can use <a href="https://github.com/yegor-pelykh/Rosterithm">Rosterithm</a> to describe a month’s scheduling needs in plain language or enter demand and rules manually, then use a solver to calculate shifts. According to its README, the local Windows desktop app presents the result in a grid for review, editing and approval.</p>

<p lang="zh-CN">项目使用 Google OR-Tools 的 CP-SAT 求解器处理排班计算；下载可选模型约需 5.3 GiB。所有数据保存在电脑上的一个 .rosterithm 文件中。这个设计也有明确边界：手工网格目前每天每人只支持一个工作时段，缺勤只能按整天记录，不支持半天缺勤或一天多个时段。项目主要支持 Windows 11 x64，采用 BSD 2-Clause 许可证；以上依据项目文档，尚未经过运行测试。</p>

<p lang="en">The project uses Google OR-Tools’ CP-SAT solver for the scheduling calculation; its optional model download requires about 5.3 GiB. Data lives in a single .rosterithm file on the computer. The manual grid currently supports one work interval per employee per day and whole-day absences, so partial-day absences and multiple daily intervals are outside its scope. The project primarily supports Windows 11 x64 and uses the BSD 2-Clause license. These details come from its documentation; the app has not been tested by our editors.</p>
