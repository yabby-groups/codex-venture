---
category: "coding"
summaryEn: "A small fictional kayak rental edit shows how to check paths, deleted lines and business constants before accepting an agent’s diff."
summaryZh: "一个虚构的皮划艇租赁示例，说明接受代理修改前如何核对路径、删除行和业务常量。"
tags: ["codex", "diff", "code-review"]
titleEn: "Read the Diff: A Cleaning Interval That Also Changes the Price"
titleZh: "读懂 Codex 的 diff：清洗间隔之外，租金也变了"
type: "tutorials"
version: "osFoundry diff example, published 2026-12-28"
verified: "2026-12-28"
status: "current"
tested: false
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2026-12-28T16:00:39+08:00"
sources: [{"title": "Cómo leer un diff de Codex CLI en osFoundry antes de aceptar el cambio", "url": "https://dev.to/bbt-es/como-leer-un-diff-de-codex-cli-en-osfoundry-antes-de-aceptar-el-cambio-46hh"}]
---
<p lang="zh-CN">要求 Codex 在同一只皮划艇的两次租赁之间留出 15 分钟清洗时间时，别只看新增的间隔规则。BBT 在 <a href="https://dev.to/bbt-es/como-leer-un-diff-de-codex-cli-en-osfoundry-antes-de-aceptar-el-cambio-46hh">osFoundry 的 diff 教程</a>中构造了一家虚拟租船店：一张增加 4 行、删除 3 行的变更卡片还把每次租赁价格从 36 改成了 42，超出了原本的要求。</p>

<p lang="en">When asking Codex to leave 15 minutes between rentals of the same kayak for cleaning, check more than the new interval rule. In its <a href="https://dev.to/bbt-es/como-leer-un-diff-de-codex-cli-en-osfoundry-antes-de-aceptar-el-cambio-46hh">osFoundry diff tutorial</a>, BBT uses a fictional rental shop to show a change card with four additions and three deletions that also raises the rental price from 36 to 42—outside the request.</p>

<p lang="zh-CN">接受修改前，先核对文件名和完整路径是否符合任务，再逐项读新增和删除的内容，特别留意价格等业务常量。增删行数可以提示改动规模，却不能证明改动都合理。对看不懂的变化，可以直接问代理：为什么清洗间隔的需求需要修改租金？</p>

<p lang="en">Before accepting a change, check whether the filename and full path fit the task, then read both additions and deletions, paying particular attention to business constants such as prices. Line counts indicate the size of an edit; they do not establish that every change belongs. When a change is unclear, ask the agent directly: why does a cleaning interval require a price change?</p>

<p lang="zh-CN">行号也要结合新旧文件看：教程中的新增行使用新文件的行号，删除行使用旧文件的行号，因此两个不同的内容可能都标着第 5 行。引用新增行提问时可用旁边显示的行号；需要核对下方未改动的上下文时，先打开文件确认位置。</p>

<p lang="en">Read line numbers in the context of the old and new files. In BBT’s example, added lines use their positions in the new file and deleted lines use positions in the old file, so two different pieces of content can both be numbered 5. Use the displayed number when asking about an addition; open the file to confirm the location when checking unchanged context below it.</p>
