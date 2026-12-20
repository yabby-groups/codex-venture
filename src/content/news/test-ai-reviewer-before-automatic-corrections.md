---
category: "coding"
summaryEn: "A reported code-classification experiment shows why teams should count both corrected errors and newly introduced mistakes before letting a second model change decisions automatically."
summaryZh: "一项代码分类实验显示，在允许第二个模型自动修改决策前，需要同时统计纠正的错误和新引入的错误。"
tags: ["ai-review", "classification", "evaluation"]
titleEn: "Measure What an AI Reviewer Breaks Before Letting It Make Changes"
titleZh: "让 AI 复核器自动改结果前，先测它改坏了多少"
type: "comparisons"
version: "2026-12-20 reported experiment"
verified: "2026-12-21"
status: "current"
tested: false
editorial: {"score": 79, "tier": "standard", "audience": "core"}
published: "2026-12-21T04:05:37+08:00"
sources: [{"title": "Should a second AI check the first one's work? Results of a small experiment", "url": "https://dev.to/maksim_pulseai/should-a-second-ai-check-the-first-ones-work-results-of-a-small-experiment-55n9"}]
---
<p lang="zh-CN">给分类结果加一个自动复核模型，可能把正确答案改坏。Maksim Pulse AI 在一项代码归属实验中报告：原始准确率为 97.2% 时，复核后降至 95.7%；复核器纠正了 93 个真实错误中的 13 个，却改坏了 61 个正确决策。</p>

<p lang="en">An automatic reviewer can turn correct classifications into mistakes. In a code-assignment experiment, Maksim Pulse AI reported that accuracy fell from 97.2% to 95.7% after review: the reviewer corrected 13 of 93 actual errors but changed 61 correct decisions into errors.</p>

<p lang="zh-CN">实验让一个较大的语言模型把 Java 应用中的代码分配给不同服务，再由 40 亿参数的 OpenJev 判断每项分配是否合适，低分决策会被移走。作者使用了 10 个已知正确答案的应用，每组包含 3,273 项决策；人为增加错误后，原准确率为 87.5% 的一组经复核升至 93.1%。</p>

<p lang="en">The experiment used a larger language model to assign code from Java applications to services. OpenJev, a 4-billion-parameter model, then judged each assignment, and low-scoring decisions were moved elsewhere. The author used 10 applications with known answers and 3,273 decisions per condition. After errors were deliberately added, review raised accuracy from 87.5% to 93.1% in one condition.</p>

<p lang="zh-CN">设计自己的复核试验时，可以先在有正确答案的样本上测原始错误率，再分别统计复核器纠正了多少错误、改坏了多少正确结果。比较复核前后的准确率，再决定是否让它自动更改结果。这是作者报告的一类任务上的单次实验，不能据此推断其他模型或任务也会得到相同收益。</p>

<p lang="en">To test a reviewer of your own, first measure the original error rate on examples with known answers. Count corrections and newly introduced mistakes separately, then compare accuracy before and after review before allowing automatic changes. This is the author's reported experiment on one kind of task; its results do not establish the same benefit for other models or tasks.</p>
