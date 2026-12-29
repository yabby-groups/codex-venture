---
category: "coding"
summaryEn: "Correct amounts and valid JSON can still conceal a lost currency or an impossible source reference. A statement extraction example shows what to check against the original."
summaryZh: "金额正确、JSON 合法，仍可能丢掉币种或引用不存在的行。一则账单提取案例说明如何对照原文核验。"
tags: ["data-extraction", "validation", "llm"]
titleEn: "The amounts are right, but the statement still needs review"
titleZh: "金额都对了，这份账单为什么还要复核"
blocks: [{"code": "{\n  \"gross\": {\"currency\": \"USD\", \"cents\": 1000, \"line\": 1},\n  \"fee\": {\"currency\": \"USD\", \"cents\": 100, \"line\": 2},\n  \"net\": {\"currency\": \"EUR\", \"cents\": 900, \"line\": 3}\n}", "file": "", "kind": "code", "language": "json", "title": {"en": "Per-entry result for the mixed-currency example", "zh": "混合币种示例的逐项结果"}}]
type: "tutorials"
version: "Documentation example, Qwen3.5 4B"
verified: "2026-12-30"
status: "current"
tested: false
editorial: {"score": 78, "tier": "standard", "audience": "core"}
published: "2026-12-30T00:00:47+08:00"
sources: [{"title": "Qwen got 26 statements right instead of 8. Why did one more need review?", "url": "https://dev.to/gordeilukianoff/qwen-got-26-statements-right-instead-of-8-why-did-one-more-need-review-2h65"}]
---
<p lang="zh-CN">三行账单的金额和币种都提对了，结果却把其中一笔标在不存在的第四行。Gordei Lukianoff 在<a href="https://dev.to/gordeilukianoff/qwen-got-26-statements-right-instead-of-8-why-did-one-more-need-review-2h65">账单提取案例</a>中报告了这个错误：来源位置也是提取结果的一部分，不能只因为金额正确就让记录自动通过。</p>

<p lang="en">A three-line statement came back with the right amounts and currency, but one entry pointed to a nonexistent fourth line. In <a href="https://dev.to/gordeilukianoff/qwen-got-26-statements-right-instead-of-8-why-did-one-more-need-review-2h65">his extraction example</a>, Gordei Lukianoff reports that error: a source location is part of the result too, so correct amounts alone are not enough to clear a record automatically.</p>

<p lang="zh-CN">另一个例子里，原文依次是 Gross USD 10.00、Fee USD 1.00 和 Net EUR 9.00。原提取格式只为整张账单保留一个币种，提示词又要求币种不一致时采用第一个；模型因此按要求输出了美元，却丢掉了净额的真实币种。只看返回的 JSON，校验器无法区分原文中的净额是美元还是欧元。下方示例按每项保留币种、金额和行号。</p>

<p lang="en">In another example, the source reads Gross USD 10.00, Fee USD 1.00, and Net EUR 9.00. The original format kept only one currency for the statement, and the prompt specified using the first currency when entries disagreed. The model followed that instruction, but the net amount’s currency was lost. A validator looking only at the returned JSON cannot tell whether the source said dollars or euros. The example below retains currency, amount and line number for each entry.</p>

<p lang="zh-CN">核验时，先按原文顺序编号，检查每个引用行是否存在；再逐行比较项目、金额和币种。三行账单若引用第四行，应标记为位置错误并交由人工复核；混合币种例子即使各项都与原文一致，也应因币种冲突交由人工复核，而不是默认为美元。对于这种行数少、格式稳定的账单，Lukianoff 认为解析器更合适；模型分数提高也不能消除对来源核验的需要。</p>

<p lang="en">To validate a result, number the source lines in order and check that every referenced line exists. Then compare the entry, amount and currency against each cited line. A reference to line four in a three-line statement is a location error and should go to human review. The mixed-currency example should also go to review for the currency conflict, even if each entry matches its source, rather than defaulting to dollars. For a short, predictable statement like this one, Lukianoff says he would use a parser; a higher model score does not remove the need to check the source.</p>
