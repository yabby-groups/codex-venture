---
category: "coding"
summaryEn: "Ali Ahmed’s passport OCR case shows how check digits narrow possible reconstructions—and why a passing line can still be wrong."
summaryZh: "Ali Ahmed 的护照 OCR 案例说明，校验位能缩小重建范围，却不能保证通过校验的每个字符都正确。"
tags: ["ocr", "mrz", "check-digits"]
titleEn: "A passport OCR line can pass its checks and still be wrong"
titleZh: "护照 OCR 通过校验，字符仍可能还原错"
type: "comparisons"
version: "TD3 护照 MRZ；作者于 2026 年 12 月 17 日发布的案例"
verified: "2026-12-18"
status: "current"
tested: false
editorial: {"score": 71, "tier": "standard", "audience": "adjacent"}
published: "2026-12-18T08:09:51+08:00"
sources: [{"title": "Reading a passport MRZ when OCR drops the < characters: rebuilding the line with check digits", "url": "https://dev.to/quantumbreakz/reading-a-passport-mrz-when-ocr-drops-the-characters-rebuilding-the-line-with-check-digits-350g"}]
---
<p lang="zh-CN">护照机器可读区（MRZ）里的 <code>&lt;</code> 既是填充符，也标记姓名之间的分隔。OCR 漏掉它后，即使补出的结果通过校验，也未必还原了原文。开发者 Ali Ahmed 在自己为年龄证明应用 Dacty 构建的设备端扫描器中遇到过字符丢失、被识别成 K 和被拆成空格的问题。</p>

<p lang="en">In a passport’s machine-readable zone (MRZ), <code>&lt;</code> serves both as padding and as a separator between names. When OCR drops it, a reconstructed line can pass its checks and still differ from the original. Developer Ali Ahmed encountered dropped fillers, fillers read as K, and text split into spaces while building an on-device scanner for Dacty, an age-proof app.</p>

<p lang="zh-CN">Ahmed 描述的处理方法针对 TD3 护照 MRZ 的第二行：利用固定字段布局，尝试把缺失的填充符放回字段，再保留所有校验位都通过的布局。校验位是根据字段内容计算出的数字，能排除不匹配的候选。作者报告，在他的测试中，当缺失的填充符位于字段末尾时，这种方法每次都准确恢复了整行；相比之下，直接把去掉填充符的文本补齐到 44 个字符，正确率只有 6.7%。这个对照说明，满足行长度本身不足以确定填充符原来的位置，而字段布局和校验位能缩小候选范围。</p>

<p lang="en">Ahmed’s method targets the second line of a TD3 passport MRZ. It uses the fixed field layout to try possible placements for missing fillers, retaining layouts that pass every check digit. A check digit is calculated from field contents and can rule out inconsistent candidates. Ahmed reports that, in his tests, the method recovered the exact line every time the missing fillers were at field ends; simply padding the stripped text to 44 characters was correct only 6.7% of the time. The comparison shows that line length alone does not establish where fillers belong, while field positions and check digits can narrow the candidates.</p>

<p lang="zh-CN">但字段内部的填充符仍可能产生通过校验的错误结果：作者报告，这类案例中有 21% 被重建成看似可信的错误行。姓名所在的第一行没有校验位，不能用同样的方法验证。Ahmed 报告，他测试的一条宽泛规则——把 <code>&lt;</code> 旁的 K 当作填充符——会错误改写 61.5% 原本识别正确的姓名，例如把 MALIK 改成 MALI。这些数字来自作者的测试，不能当作普遍准确率。对 OCR 后处理而言，应保留无法验证的字符和候选差异，并在需要确定身份信息时交由人工确认。本文依据作者的公开说明整理，未复现其测试。</p>

<p lang="en">A filler inside a field can still produce a wrong result that passes the checks: Ahmed reports that 21% of those cases reconstructed to a confidently wrong line. The first line, which contains the name, has no check digit to validate it in the same way. He reports that a broad rule he tested—treating a K next to <code>&lt;</code> as a filler—incorrectly changed 61.5% of names that OCR had read correctly, including turning MALIK into MALI. These figures are from his tests, not general accuracy rates. OCR post-processing should preserve characters and candidate differences that cannot be verified and request human confirmation when identity details must be certain. This article is based on the author’s public account; we did not reproduce his tests.</p>
