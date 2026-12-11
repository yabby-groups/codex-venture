---
category: "coding"
summaryEn: "In the plugin creator’s coffee shop test, Claude Code took about 73 minutes on its own and 19 with the plugin. The two runs suggest separate launch checks for leftover English and the language of linked pages."
summaryZh: "在插件作者的咖啡店站点自测中，单用 Claude Code 约花 73 分钟，接入插件后约花 19 分钟。上线前可以分开查两件事：有没有漏译，链接跳到哪种语言的页面。"
tags: ["claude-code", "wordpress", "localization"]
titleEn: "One WordPress site, two Claude Code runs: leftover English, then complete copy and matching links"
titleZh: "Claude Code 两轮翻译咖啡店网站：单用时两次提示补漏，接插件后三语文案与链接达标"
type: "stories"
version: "2026-12-05 WordPress case study"
verified: "2026-12-11"
status: "current"
tested: false
editorial: {"score": 71, "tier": "standard", "audience": "core"}
published: "2026-12-11T20:03:38+08:00"
sources: [{"title": "Claude Code translated my WP site 4 times faster with a translation plugin", "url": "https://gatoaitranslations.com/blog/claude-code-alone-vs-gato-agent-bridge"}]
---
<p lang="zh-CN">给一家咖啡店的 WordPress 站点做翻译时，Leonardo Losoviz 单用 Claude Code 发了六次提示，其中两次是为了补译仍显示为英文的文案。他在 2026 年 12 月 5 日发表的文章里记录，这一轮约花了 73 分钟。第二轮沿用同一个站点和模型，接入他自己开发的 Gato AI Translations for Polylang，通过插件的 Agent Bridge 让 Claude Code 调用翻译功能。他在开场提示里多加了一句话，这轮约花了 19 分钟，只发了一次提示。 <a href="https://gatoaitranslations.com/blog/claude-code-alone-vs-gato-agent-bridge">Losoviz 的原文</a></p>

<p lang="en">Leonardo Losoviz sent six prompts when he used Claude Code alone to translate a coffee shop’s WordPress site. Two of those prompts asked it to translate text that was still in English. In his December 5, 2026 account, he puts that run at about 73 minutes. For the second run, he kept the site and model the same, gave Claude Code access to his own Gato AI Translations for Polylang plugin through its Agent Bridge, and added a sentence to the opening prompt. He reports about 19 minutes and one prompt. <a href="https://gatoaitranslations.com/blog/claude-code-alone-vs-gato-agent-bridge">Losoviz’s original account</a></p>

<p lang="zh-CN">据 Losoviz 记录，第二轮结束时，西班牙语、德语和日语的文案都已译齐，站内链接也都指向对应语言的页面。这两项可以在上线前分别验收。逐页查看是否还有英文文案，再从各语言版本点开站内链接，确认落地页仍是同一种语言。如果文案已经齐了，链接还要反复修，可以先挑几条交给现有翻译插件处理，再检查跳转结果。两轮耗时来自插件作者在单个站点上的自测，开场提示也有差异。</p>

<p lang="en">Losoviz reports that the second run translated all the copy into Spanish, German, and Japanese and sent internal links to pages in the matching language. Before launch, check each page for leftover English, then follow internal links from each language version and verify the language of the destination. If the copy is complete but links still need repeated fixes, try letting your translation plugin handle a few of them and check where they land. The timings come from the plugin creator’s test on one site, and the opening prompt changed between runs.</p>
