---
category: "coding"
summaryEn: "A scanner’s apparent 1.9-fold gap included alerts concentrated in a few files. The author’s review shows why source context matters before comparing counts."
summaryZh: "扫描器显示的 1.9 倍差距中，部分告警集中在少数文件。作者的复盘说明比较数量前为什么要先看原文。"
tags: ["ai-skills", "security", "false-positives"]
titleEn: "Before ranking AI Skill risks, open the flagged files"
titleZh: "比较 AI Skill 风险前，先打开告警对应的文件"
blocks: [{"kind": "notice", "text": {"en": "Review record: alert location; surrounding source text; whether the command executes; preliminary finding; conditions requiring further investigation.", "zh": "复核记录：告警位置；周边源文；命令是否实际执行；初步结论；需要继续调查的条件。"}, "title": {"en": "Reusable review record", "zh": "可复用的复核记录"}}]
type: "workflows"
version: "skillvet v0.4.0 raw scan"
verified: "2026-12-30"
status: "current"
tested: false
editorial: {"score": 76, "tier": "standard", "audience": "core"}
published: "2026-12-30T00:00:47+08:00"
sources: [{"title": "240 AI Skill Repos Later: How a 1.9 False Alarm Shaped skillvet v0.5.0", "url": "https://dev.to/wasabi_hu_d2b4b4d9b9f6bda/240-ai-skill-repos-later-how-a-19x-false-alarm-shaped-skillvet-v050-10ai"}]
---
<p lang="zh-CN">一批 AI Skills 扫描结果显示，中国生态样本的非 PASS 比例约为另一组的 1.9 倍。但 Wasabi 在<a href="https://dev.to/wasabi_hu_d2b4b4d9b9f6bda/240-ai-skill-repos-later-how-a-19x-false-alarm-shaped-skillvet-v050-10ai">扫描复盘</a>中发现，中国样本的 44 条零宽字符告警有 42 条来自同一仓库的 Markdown 笔记；作者检查源文件后认为，它们是复制中文文字时带入的字符。</p>

<p lang="en">One scan of AI Skills showed a non-PASS rate for the Chinese ecosystem sample about 1.9 times that of the other group. But in <a href="https://dev.to/wasabi_hu_d2b4b4d9b9f6bda/240-ai-skill-repos-later-how-a-19x-false-alarm-shaped-skillvet-v050-10ai">a review of the scan</a>, Wasabi reports that 42 of the Chinese sample’s 44 zero-width-character alerts came from Markdown notes in one repository. After checking the source files, the author attributed them to characters carried over when Chinese prose was copied.</p>

<p lang="zh-CN">作者还发现，中国样本的六条 BLOCK 判定中，有四条来自同一个 shell 脚本：它只是用 echo 打印了一条安装提示，随后退出。复核这类告警时，先记录告警位置并阅读周边源文，判断命令是被引用、打印还是实际执行；再写下初步结论。若周边代码显示命令可能被执行，或仅凭当前片段无法判断执行路径，就继续调查，而不要仅凭打印语句下结论。</p>

<p lang="en">The author also found that four of the Chinese sample’s six BLOCK verdicts came from one shell script that used echo to print an installation hint and then exited. For an alert like this, record its location and read the surrounding source to determine whether the command is quoted, printed, or actually executed. Record a preliminary finding, and investigate further if nearby code could execute the command or the available excerpt does not establish the execution path.</p>

<p lang="zh-CN">这些数字来自 skillvet v0.4.0 对两组各 50 个仓库的原始扫描；两组的选取范围不同，告警也不等于已确认的风险。作者没有给出校准后全量重扫的比例，因此这次复盘不能证明修正后的差距有多大。</p>

<p lang="en">These figures are from skillvet v0.4.0’s raw scan of two groups of 50 repositories selected from different scopes. An alert is not the same as a confirmed risk. The author did not report a full rescan after calibration, so the review does not establish the size of any corrected gap.</p>
