---
category: "open-source"
summaryEn: "Keep the selectable text in a digital contents page, make scanned pages searchable in Chinese and English, and check the result against headings you can see."
summaryZh: "电子目录和扫描正文合在一个 PDF 里时，用 OCRmyPDF 保留已有文字，为扫描页补上中英文搜索，再用已知标题检查结果。"
tags: ["ocrmypdf", "tesseract", "pdf", "ocr"]
titleEn: "Make scanned PDF pages searchable while keeping existing text"
titleZh: "给 PDF 的扫描页补上搜索，保留电子目录的文字"
blocks: [{"code": "tesseract --list-langs\nocrmypdf --mode skip -l chi_sim+eng scan.pdf searchable.pdf", "file": "", "kind": "code", "language": "bash", "title": {"en": "Add searchable text to a mixed Chinese-English PDF", "zh": "给中英混排 PDF 添加可搜索文字"}}]
type: "tutorials"
version: "OCRmyPDF versions with --mode support"
verified: "2026-11-29"
status: "current"
tested: false
editorial: {"score": 73, "tier": "standard", "audience": "adjacent"}
published: "2026-11-29T12:03:35+08:00"
sources: [{"title": "Adding Searchable Text to a Scanned Paper with OCRmyPDF", "url": "https://dev.to/landisaac1/adding-searchable-text-to-a-scanned-paper-with-ocrmypdf-ci3"}]
---
<p lang="zh-CN">一本报告的电子目录可以选中文字，后面的扫描正文却连印在页首的标题都搜不到。Isaac Land 的教程给出了适合这种文件的做法。用 OCRmyPDF 跳过已有文字的页，让 Tesseract 识别扫描页上的印刷文字，把可搜索的文字层写进一份新 PDF。<a href="https://dev.to/landisaac1/adding-searchable-text-to-a-scanned-paper-with-ocrmypdf-ci3">Land 的 OCRmyPDF 教程</a></p>

<p lang="en">You can select text in a report’s digital contents page, yet searching for a heading printed on a scanned page returns nothing. Isaac Land’s walkthrough gives a way to handle that mix. Use OCRmyPDF to skip pages that already contain text and let Tesseract recognize the print on scanned pages, then save the searchable text layer in a new PDF. <a href="https://dev.to/landisaac1/adding-searchable-text-to-a-scanned-paper-with-ocrmypdf-ci3">Land’s OCRmyPDF walkthrough</a></p>

<p lang="zh-CN">下面的命令适用于支持 <code>--mode</code> 的 OCRmyPDF 版本，并且需要装好 Tesseract 的简体中文和英文语言数据。先查看语言列表，确认有 <code>chi_sim</code> 和 <code>eng</code>，再用两个不同的文件名保留原件和输出。若某些扫描页已有一层识别质量很差的 OCR，教程给出的处理选项是 <code>--mode redo</code>，用于重做旧识别层。<a href="https://dev.to/landisaac1/adding-searchable-text-to-a-scanned-paper-with-ocrmypdf-ci3">模式与语言设置</a></p>

<p lang="en">The commands below apply to OCRmyPDF versions that support <code>--mode</code>, with Tesseract data installed for Simplified Chinese and English. Check that the language list contains <code>chi_sim</code> and <code>eng</code>, then use separate filenames for the original and the output. If some scanned pages already have a low-quality OCR layer, the walkthrough points to <code>--mode redo</code> to replace it. <a href="https://dev.to/landisaac1/adding-searchable-text-to-a-scanned-paper-with-ocrmypdf-ci3">Mode and language settings</a></p>

<p lang="zh-CN">打开输出文件，先确认电子目录仍能选中文字，再到扫描页上各找一个已知的中文标题和英文词，用 PDF 搜索定位。找不到时，可以先在对应页复制一小段文字，对照原图判断是没有可用文字层，还是字被识别错了。</p>

<p lang="en">Open the output PDF and check that you can still select text in the digital contents page. Then search for a known Chinese heading and an English word from the scanned pages. If a search misses, try copying a short passage from that page and comparing it with the image to see whether the text layer is missing or the characters were misread.</p>
