---
category: "coding"
summaryEn: "A developer’s invoice workflow filtered duplicate and blank inputs before calling a model. The account offers a practical starting point for reducing unnecessary calls and exposing bad inputs."
summaryZh: "一位开发者在发票流程中先过滤重复件和空白输入，再调用模型。这个案例提供了减少无效调用、明确暴露输入问题的起点。"
tags: ["automation", "llm", "document-processing"]
titleEn: "Catch blank scans and duplicates before calling a model"
titleZh: "调用模型前，先拦住空白扫描和重复文件"
type: "workflows"
version: "作者于 2026-12-22 发表的单个发票流程案例"
verified: "2026-12-22"
status: "current"
tested: false
editorial: {"score": 72, "tier": "standard", "audience": "core"}
published: "2026-12-22T08:07:20+08:00"
sources: [{"title": "Deterministic pre-checks before LLM calls: lessons from small business workflows", "url": "https://dev.to/safaktepecik/deterministic-pre-checks-before-llm-calls-lessons-from-small-business-workflows-264j"}]
---
<p lang="zh-CN">处理发票、表单或邮件时，可以先用普通代码检查输入，再把通过检查的材料送给语言模型。自动化开发者 Safak Tepecik 报告，他的一个发票流程中约 18% 的输入是重复文件、空白扫描或误入收件箱的通讯；加入哈希查重、最短文本长度和关键词检查后，几乎全部被过滤，模型账单也下降了大致相同的比例。</p>

<p lang="en">When processing invoices, forms, or email, ordinary code can check inputs before they reach a language model. Automation developer Safak Tepecik reports that about 18% of inputs in one invoice workflow were duplicates, blank scans, or newsletters sent to the wrong inbox. Hash checks, a minimum text length, and a keyword filter removed almost all of them, and he reports that the model bill fell by roughly the same share.</p>

<p lang="zh-CN">可以先检查文件是否为空、损坏或类型不符，再检查提取出的文本是否足够长，以及相同输入是否已经处理过。关键词规则应按实际材料调整；被拦截的文件应返回明确原因，留给人查看。Tepecik 指出，空白页交给模型可能产生看似合理的虚构内容，而入口检查能让这类问题显式暴露。他报告的是单个流程的经验，节省比例不能直接推广到其他场景。</p>

<p lang="en">Start by checking whether a file is empty, corrupt, or of the wrong type; then check whether the extracted text is long enough and whether the same input has already been processed. Tune keyword rules to the documents you actually receive, and return a clear reason for rejected files so a person can review them. Tepecik notes that a model may produce plausible invented values from a blank page, whereas an entry check can make the problem explicit. His results describe one workflow, so the savings should not be assumed elsewhere.</p>
