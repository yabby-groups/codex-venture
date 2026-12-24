---
category: "open-source"
summaryEn: "Docling 2.159.2 preserves units, XBRL dimensions, and authored figure alt text that can otherwise vanish without an extraction error."
summaryZh: "Docling 2.159.2 修复货币单位、XBRL 维度和论文图像替代文本在抽取中丢失的问题。"
tags: ["docling", "document-parsing", "xbrl", "accessibility"]
titleEn: "Docling 2.159.2 preserves units, XBRL dimensions, and alt text"
titleZh: "Docling 2.159.2 保住单位、XBRL 维度与替代文本"
editorial: {"score": 75, "tier": "standard", "audience": "adjacent"}
published: "2026-12-24T10:00:26+08:00"
sources: [{"title": "v2.159.2", "url": "https://github.com/docling-project/docling/releases/tag/v2.159.2"}]
---
<h2><span lang="zh-CN">Docling 2.159.2 重点修复抽取后悄悄丢失的语义字段</span><span lang="en">Docling 2.159.2 targets semantic fields that can silently disappear during extraction</span></h2>

<p lang="zh-CN">Docling v2.159.2 修复了 XLSX 数字格式中的货币代码和单位保留问题，也保留了 XBRL 已报告事实的维度信息。这些字段缺失时，文档仍可能成功转换，却会让财务数值失去单位或让后续分析把不同维度的事实混在一起。</p>

<p lang="en">Docling v2.159.2 fixes preservation of currency codes and units in XLSX number formats and keeps dimensions attached to reported XBRL facts. Extraction can still appear successful when these fields are lost, but downstream analysis may then lack the unit for a financial value or mix facts from different dimensions.</p>

<p lang="zh-CN">同一版本还修复了 JATS 论文中的作者图像替代文本、PPTX 图表标题中的 Symbol 字体字符，以及对畸形 XBRL reference URL 的处理。批量解析财报、论文和演示文稿时，更新后应针对金额单位、事实维度和 figure alt text 做抽查，而不只检查 Markdown 是否生成。</p>

<p lang="en">The release also preserves authored figure alternative text in JATS papers, maps Symbol-font characters in PPTX chart titles, and refuses malformed XBRL reference URLs instead of aborting the load. After upgrading a pipeline for financial reports, papers, or slides, spot-check amount units, fact dimensions, and figure alt text rather than checking only whether Markdown was produced.</p>
