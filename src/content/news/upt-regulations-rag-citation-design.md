---
category: "coding"
summaryEn: "A student project built around four university PDFs shows how to format citations readers can follow. Its free demo can take about a minute to wake after inactivity."
summaryZh: "这个学生项目用四份校规 PDF 做问答，提供了一种方便读者翻回原文的引用格式。免费演示闲置后可能要等约一分钟才能打开。"
tags: ["rag", "pdf", "citations"]
titleEn: "A campus rules chatbot that points readers to the regulation, article, and page"
titleZh: "校规问答怎么让人查到原文？这个项目给出规章、条款和页码"
type: "workflows"
version: "2026-12-03 documentation scope · UPT project README and 2026-11-29 write-up"
verified: "2026-12-03"
status: "current"
tested: false
editorial: {"score": 75, "tier": "standard", "audience": "core"}
published: "2026-12-03T20:00:35+08:00"
sources: [{"title": "Construimos un asistente RAG para los reglamentos de nuestra universidad (y lo desplegamos gratis)", "url": "https://dev.to/jhonyvargas/construimos-un-asistente-rag-para-los-reglamentos-de-nuestra-universidad-y-lo-desplegamos-gratis-1cac"}, {"title": "Targeted research", "url": "https://github.com/JhonyVargas/asistente-reglamentos-upt"}]
---
<p lang="zh-CN">一门课第四次没通过，应该翻哪份校规？JhonyVargas 用这个问题介绍了秘鲁塔克纳私立大学（UPT）的校规问答课程项目。团队用四份合计 101 页的 PDF 做资料库。按仓库说明，回答会给出规章、条款和页码，让学生知道该打开哪份文件、翻到哪里。<a href="https://github.com/JhonyVargas/asistente-reglamentos-upt">项目仓库</a> · <a href="https://dev.to/jhonyvargas/construimos-un-asistente-rag-para-los-reglamentos-de-nuestra-universidad-y-lo-desplegamos-gratis-1cac">作者的构建记录</a></p>

<p lang="en">Which university regulation should you open if you fail a course for the fourth time? JhonyVargas uses that question to introduce a class project about academic rules at Universidad Privada de Tacna (UPT) in Peru. The team used four PDFs totaling 101 pages. According to the repository, answers identify the regulation, article, and page so a student knows which document to open and where to look. <a href="https://github.com/JhonyVargas/asistente-reglamentos-upt">Project repository</a> · <a href="https://dev.to/jhonyvargas/construimos-un-asistente-rag-para-los-reglamentos-de-nuestra-universidad-y-lo-desplegamos-gratis-1cac">Author’s build write-up</a></p>

<p lang="zh-CN">作者把建索引放在问答之前。收到问题时，系统从现成索引中找出相关片段，再把片段交给模型组织回答。这就是检索增强生成（RAG）在这里的用法。把这种设计用到团队手册时，可以给索引里的每个片段保留文件名、条款号和页码。用一条虚构手册条款做示意。交给模型的片段标为「Team-Handbook.pdf，第 4.2 条，第 7 页」，原文是「正式员工因公出差，可报销往返机场的公共交通费用」。如果问题是「我是正式员工，这次出差坐机场巴士，能报销吗？」，回答可以是「可以。正式员工因公出差乘坐机场巴士，车费可报销（Team-Handbook.pdf，第 4.2 条，第 7 页）」。验收时让读者翻回第 7 页，记录原文依据「可报销往返机场的公共交通费用」，并核对三个适用条件：正式员工、因公出差、费用属于往返机场的公共交通。</p>

<p lang="en">The author describes building the index ahead of time. At query time, the app retrieves relevant passages from that index and gives them to the model to compose an answer. That is retrieval-augmented generation, or RAG, in this project. For a team handbook, keep the filename, section number, and page with each indexed passage. In a fictional handbook example, the passage sent to the model is labeled “Team-Handbook.pdf, section 4.2, page 7” and reads, “Regular employees traveling on company business may claim public transit fares to and from the airport.” If a regular employee asks whether they can claim an airport bus fare on a business trip, the answer could read, “Yes. Regular employees can claim airport bus fares on business trips (Team-Handbook.pdf, section 4.2, page 7).” As an acceptance check, have a reader turn to page 7, record the supporting words “may claim public transit fares to and from the airport,” and check that all three conditions apply. The traveler is a regular employee, the trip is for company business, and the fare is for public transit to or from the airport.</p>

<p lang="zh-CN">这是非官方课程项目。仓库提示，免费演示闲置后，首次打开可能要等约一分钟。这里依据仓库和作者文章介绍设计。演示的页码准确性和条款适用性仍待实测，涉及学籍决定时应以校方现行规章为准。</p>

<p lang="en">This is an unofficial class project. The repository says the free demo can take about a minute to wake up after inactivity. This account covers the design described in the repository and the author’s write-up. Page accuracy and whether the cited rules apply still need testing. For decisions about academic standing, consult the university’s current regulations.</p>
