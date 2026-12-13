---
category: "audio"
summaryEn: "The project reads English arXiv papers from LaTeX source, brings up figures in the browser, and exports chaptered M4B files for listening on the go."
summaryZh: "这款工具从 LaTeX 源码朗读英文 arXiv 论文，在浏览器里跟读展示图表，也可导出带章节的 M4B 供通勤时收听。"
tags: ["arxiv", "audiobooks", "claude"]
titleEn: "Ask a question mid-paper, then pick up where you left off"
titleZh: "听 arXiv 论文时可以插话提问，听完再接着读"
editorial: {"score": 83, "tier": "standard", "audience": "core"}
published: "2026-12-13T22:00:48+08:00"
sources: [{"title": "Jaseelkt007/paper-audiobook", "url": "https://github.com/Jaseelkt007/paper-audiobook"}]
---
<p lang="zh-CN">听到论文里一个陌生术语时，paper-audiobook 可以暂停朗读，接收口头提问，念出 Claude 的回答，再从中断处接着读。按项目作者 Jaseelkt007 的说明，浏览器会在正文提到图表时展示相应图表。音轨以论文原文为主，参考文献和引文编号等内容会从朗读中省略。</p>

<p lang="en">If an unfamiliar term comes up while you’re listening to a paper, paper-audiobook can pause for a spoken question, read Claude’s answer aloud, and resume where you stopped. Maintainer Jaseelkt007 says the browser shows figures and tables as the text refers to them. The narration follows the paper’s wording and skips elements such as references and citation markers.</p>

<p lang="zh-CN">需要随时提问和看图表时，可以用浏览器。通勤时只想听，可以带走带章节的 M4B，或按小节导出的 MP3。项目用 Kokoro 和 Whisper 在本机完成朗读和语音识别，内容问答交给 Claude。</p>

<p lang="en">Use the browser when you want to ask questions or see a figure. For a commute, the project exports a chaptered M4B or one MP3 per section. Kokoro and Whisper handle narration and speech recognition on the device, while Claude handles questions about the paper.</p>

<p lang="zh-CN">先检查论文是否为英文、能否取得 LaTeX 源码。项目文档列出 Linux 和 Windows WSL2，并注明 macOS 尚未测试。本稿依据 README，未运行项目。<a href="https://github.com/Jaseelkt007/paper-audiobook">项目仓库与运行要求</a></p>

<p lang="en">Check that the paper is in English and that its LaTeX source is available. The docs list Linux and Windows via WSL2 and describe macOS as untested. This write-up is based on the README without running the project. <a href="https://github.com/Jaseelkt007/paper-audiobook">Project repository and requirements</a></p>
