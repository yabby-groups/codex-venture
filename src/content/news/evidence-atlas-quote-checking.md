---
category: "open-source"
summaryEn: "Evidence Atlas checks the wording of direct quotes against their cited source blocks. A mismatch returns exit status 4, which a submission workflow can use to stop the draft."
summaryZh: "Evidence Atlas 按引用的来源块逐字核对直接引语。文字对不上时返回退出码 4，交稿流程可以据此拦下稿件。"
tags: ["research", "citations", "cli"]
titleEn: "Evidence Atlas can stop a draft when a quote doesn’t match its source"
titleZh: "Evidence Atlas 能在交稿前拦下对不上出处的引语"
type: "open-source"
version: "2026-11-29 repository documentation"
verified: "2026-11-29"
status: "current"
tested: false
project: "1105b025d1ad961ae8d0bb740385e807d390f7b30ccc929c71ac2415fe466c65"
editorial: {"score": 77, "tier": "standard", "audience": "core"}
published: "2026-11-29T12:05:13+08:00"
sources: [{"title": "sumitjadhav1703/Evidence-Atlas", "url": "https://github.com/sumitjadhav1703/Evidence-Atlas"}]
---
<p lang="zh-CN">Sumit Jadhav 的开源项目 Evidence Atlas 把来源保存成带锚点的文本块，再逐条核对报告里用双引号标出的引语。项目 README 的示例中，一处引语在它所引用的块 <code>[S1#B4]</code> 里找不到。命令行工具会报出引语在稿件中的位置和对应的块编号，并以状态码 4 退出。<a href="https://github.com/sumitjadhav1703/Evidence-Atlas">项目仓库</a></p>

<p lang="en">Sumit Jadhav’s open-source Evidence Atlas saves sources as anchored text blocks and checks each double-quoted passage in a report against the block it cites. In the README example, a quote cannot be found in its cited block, <code>[S1#B4]</code>. The CLI reports the quote’s location in the draft and the cited block ID, then exits with status 4. <a href="https://github.com/sumitjadhav1703/Evidence-Atlas">Project repository</a></p>

<p lang="zh-CN">如果报告模板要求每处直接引语都带上来源块编号，交稿流程就可以用这个退出码拦下文字对不上的稿件。检查通过后，引语是否保留了原意、转述是否准确，仍由编辑判断。项目采用 MIT 许可，检查行为依据 README 示例，未运行验证。</p>

<p lang="en">If the report template requires a source block ID for each direct quote, the submission workflow can use that exit status to stop drafts with mismatched wording. Editors still need to judge whether quotes preserve the source’s meaning and whether paraphrases are accurate. The project is MIT-licensed. The behavior described here comes from the README example and was not tested independently.</p>
