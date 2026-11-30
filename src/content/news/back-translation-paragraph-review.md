---
category: "coding"
summaryEn: "An English–Polish blog checks its latest draft with a fresh back-translation. Add paragraph-level chrF scores to decide where human review should start."
summaryZh: "一个英波双语博客用当前译稿独立生成回译。把 chrF 分数落到段落，就能决定人工审稿先看哪里。"
tags: ["localization", "back-translation", "chrf"]
titleEn: "Use back-translation to find which paragraphs need a second look"
titleZh: "把译文翻回原语言，找出发布前最该重读的段落"
type: "workflows"
version: "English–Polish publishing workflow described on 2026-11-29"
verified: "2026-11-30"
status: "current"
tested: false
editorial: {"score": 81, "tier": "standard", "audience": "core"}
published: "2026-11-30T18:28:52+08:00"
sources: [{"title": "A translation has to survive the trip back", "url": "https://dev.to/aft3r_d0t/a-translation-has-to-survive-the-trip-back-1n07"}]
---
<p lang="zh-CN">维护英波双语博客的 aft3r_d0t 在发布前会把波兰语稿翻回英语。回译只读取当前的波兰语稿，再把回译结果与英文原稿比较。作者用这一关拦下疑似有内容丢失的稿件，译稿扩写后也会重新生成回译。<a href="https://dev.to/aft3r_d0t/a-translation-has-to-survive-the-trip-back-1n07">aft3r_d0t 的流程记录</a></p>

<p lang="en">Before publishing on their English–Polish blog, aft3r_d0t translates the Polish draft back into English. The back-translator reads only the current Polish draft, and its output is then compared with the English original. The author uses this check to hold drafts that appear to have lost content and regenerates the back-translation when the translated draft grows. <a href="https://dev.to/aft3r_d0t/a-translation-has-to-survive-the-trip-back-1n07">aft3r_d0t's workflow notes</a></p>

<p lang="zh-CN">接到自己的发布流程里，可以先给对应段落配上同一个编号。译稿改动后，用当前版本重新回译，再对齐原文和回译，逐段计算 chrF。chrF 通过比较两段文字共有的短字符序列来打分。把低分段落连同原文、译文和回译一起交给审稿人，遇到缺段也直接标出来。</p>

<p lang="en">To adapt the workflow, start by giving corresponding paragraphs the same ID. After an edit, back-translate the current draft, align it with the original, and calculate chrF for each paragraph. ChrF scores overlap in short character sequences. Give reviewers the original, translation, and back-translation for each low-scoring paragraph, and flag any missing paragraph directly.</p>

<p lang="zh-CN">用自己认可的改写和已知漏译的样本来定复核线，看看两类样本各有多少会被标出。措辞换得多可能拉低分数，一个漏掉的否定词也可能留下很高的字符重合度。涉及数字、条件或否定的句子，仍值得直接对照原文和译文。</p>

<p lang="en">Set the review threshold using rewrites you've approved and examples with known omissions, then see how often each group gets flagged. Extensive rewording can lower the score, while a dropped negation can leave most characters intact. For sentences with numbers, conditions, or negation, compare the translation directly with the original.</p>
