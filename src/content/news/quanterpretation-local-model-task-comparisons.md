---
category: "coding"
summaryEn: "Quanterpretation proposes comparing local models and quantizations with your own YAML prompts, alongside speed and memory measurements."
summaryZh: "Quanterpretation 用自己的 YAML 提示词比较本地模型和量化版本，同时记录速度与内存占用。"
tags: ["local-llm", "ollama", "llama-cpp", "evaluation"]
titleEn: "Compare local models with the tasks you actually run"
titleZh: "用自己的任务比较本地模型和量化版本"
type: "insights"
version: "README，核实于 2027-01-02"
verified: "2027-01-03"
status: "current"
tested: false
editorial: {"score": 70, "tier": "standard", "audience": "core"}
published: "2027-01-03T00:04:14+08:00"
sources: [{"title": "I built a tool that tests local LLMs on your own prompts", "url": "https://github.com/manojmannava10/quanterpretation"}]
---
<p lang="zh-CN">选本地模型时，同一个模型的不同量化版本可能在资源占用和回答效果之间作出不同取舍。Quanterpretation 的作者 Manoj Mannava 提出一种比较方式：把自己的任务写成 YAML 测试提示词，再让工具针对 Ollama 或 llama.cpp 模型记录回答质量、速度和内存占用。</p>

<p lang="en">Different quantizations of a local model can make different tradeoffs between resource use and answer quality. Quanterpretation author Manoj Mannava proposes a way to compare them: write your own tasks as YAML test prompts, then use the tool to record answer quality, speed, and memory use for models running through Ollama or llama.cpp.</p>

<p lang="zh-CN">项目 README 展示了一次在 16GB 内存的 M2 Pro 上运行的示例，并称工具会生成比较报告。这个演示可以帮助读者理解工作流程，但并不能证明某个模型在其他任务或机器上表现最好。想进一步了解测试集和报告的读者可以查看<a href="https://github.com/manojmannava10/quanterpretation">项目主页</a>；本文依据项目资料撰写，编辑部未运行该工具。</p>

<p lang="en">The project README shows an example run on an M2 Pro with 16 GB of memory and says the tool produces a comparison report. The demonstration illustrates the workflow, but it does not establish which model will perform best on other tasks or machines. The <a href="https://github.com/manojmannava10/quanterpretation">project page</a> is the place to explore the test suite and reports; this article is based on project documentation, and the editorial team did not run the tool.</p>
