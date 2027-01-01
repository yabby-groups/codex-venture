---
category: "open-source"
summaryEn: "Hybrid Brigade splits long-document work between local and cloud models, with explicit limits on privacy checks and reproducibility."
summaryZh: "Hybrid Brigade 将长文处理分给本地与云端模型，并明确列出隐私检查和评分复现的限制。"
tags: ["local-models", "cloud-models", "documents"]
titleEn: "Hybrid Brigade compresses documents locally before sending them to a cloud model"
titleZh: "先在本地压缩长文，再交给云模型回答"
type: "open-source"
version: "README verified 2027-01-01"
verified: "2027-01-01"
status: "current"
tested: false
project: "a926292c6fd545d765119750ce756ae66e5bb1c7a79bb8b215d141493ac0b91e"
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2027-01-01T14:00:26+08:00"
sources: [{"title": "myntstudios/hybrid-brigade", "url": "https://github.com/myntstudios/hybrid-brigade"}]
---
<p lang="zh-CN">处理长文档时，<a href="https://github.com/myntstudios/hybrid-brigade">Hybrid Brigade</a> 让本地模型先压缩输入，再由云端模型生成回答，最后交给本地模型检查。项目 README 将它描述为 Python 库、命令行工具和兼容 OpenAI 的服务器；这种分工旨在减少发送给云端的内容，但压缩也可能丢失回答所需的信息。</p>

<p lang="en">For long documents, <a href="https://github.com/myntstudios/hybrid-brigade">Hybrid Brigade</a> uses a local model to compress the input, a cloud model to write the answer, and the local model to check it. The README describes a Python library, command-line tool and OpenAI-compatible server. The division aims to reduce what is sent to the cloud, though compression can also discard information needed for the answer.</p>

<p lang="zh-CN">项目明确指出，隐私检查只匹配已知模式，目前只能识别社会安全号码，不能代替完整的数据防泄漏措施；最终检查的质量也取决于本地模型。作者展示的各项评分每个任务只有一次运行，且任务文档未公开，无法复现。本文依据文档整理，尚未实际运行。</p>

<p lang="en">The project says its privacy check matches known patterns and currently detects only Social Security numbers, so it is not a substitute for comprehensive data-loss prevention. The final check is also limited by the local model. The author reports only one run per task for the published scores, and the task documents are unavailable for reproduction. This account is based on documentation, without an execution test.</p>
