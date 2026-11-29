---
category: "open-source"
summaryEn: "Inferdiff gives developers a way to check OpenAI-compatible streams for incomplete tool arguments or buffered output and save the findings in a standalone HTML report."
summaryZh: "Inferdiff 可以对 OpenAI 兼容流式端点做检查。遇到工具参数缺失或疑似中继缓冲时，可以生成单文件 HTML 报告供团队复查。"
tags: ["inferdiff", "streaming", "tool-calling"]
titleEn: "Inferdiff checks for truncated tool calls after HTTP 200"
titleZh: "HTTP 200 后工具参数只到一半，Inferdiff 可以检查流式端点"
editorial: {"score": 78, "tier": "standard", "audience": "core"}
published: "2026-11-30T03:33:42+08:00"
sources: [{"title": "ApacheWang/inferdiff", "url": "https://github.com/ApacheWang/inferdiff"}]
---
<p lang="zh-CN">流式接口返回 HTTP 200 后，客户端仍可能只收到半截工具调用参数，拼不出完整的 JSON。ApacheWang 的开源工具 Inferdiff 提供了一个名为 doctor 的检查入口。项目 README 把工具调用 JSON 截断和中继缓冲列为排查对象。后者会让本应逐步到达的输出攒到一起再交给客户端。</p>

<p lang="en">A streaming endpoint can return HTTP 200 and still leave the client with only half the arguments it needs to assemble a tool call as valid JSON. Inferdiff, an open-source tool from ApacheWang, provides a check called doctor. The project README lists truncated tool-call JSON and relay buffering as problems to investigate. With buffering, output that should arrive incrementally can reach the client in a batch.</p>

<p lang="zh-CN">README 分别给出了本地推理服务和 OpenAI 兼容中继的检查入口，并展示了如何生成单文件 HTML 报告。碰到偶发的半截参数，可以先对出问题的端点运行 doctor，留下报告供同事复查。工具需要 Python 3.11 或更高版本，采用 MIT 许可证。本文依据项目文档，未运行检查。<a href="https://github.com/ApacheWang/inferdiff">Inferdiff 仓库与使用说明</a></p>

<p lang="en">The README shows how to run checks against a local inference server or an OpenAI-compatible relay and generate a standalone HTML report. If tool arguments sometimes arrive incomplete, run doctor against the endpoint in question and save the report for teammates to review. Inferdiff requires Python 3.11 or later and uses the MIT license. This brief draws on the project documentation and did not run the check. <a href="https://github.com/ApacheWang/inferdiff">Inferdiff repository and usage notes</a></p>
