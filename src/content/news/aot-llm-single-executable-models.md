---
category: "coding"
summaryEn: "aot-llm packages supported GGUF models into native executables or C libraries, with a distinction between warm-cache and cold-cache startup."
summaryZh: "aot-llm 可将受支持的 GGUF 模型打包成原生程序或 C 库；判断启动速度时，要区分热缓存与冷缓存。"
tags: ["local-models", "gguf", "deployment"]
titleEn: "A local model in one executable still has weights to read"
titleZh: "把本地模型打包成一个程序，冷启动仍要读取权重"
type: "insights"
version: "README verified 2026-12-14"
verified: "2026-12-15"
status: "current"
tested: false
editorial: {"score": 74, "tier": "standard", "audience": "core"}
published: "2026-12-15T00:02:55+08:00"
sources: [{"title": "Show HN: Compile a local AI model into one native executable", "url": "https://github.com/p10node/aot-llm"}]
---
<p lang="zh-CN">把小模型随离线工具分发时，aot-llm 提供了一种打包方式：项目 README 称，它能把受支持的量化 GGUF 模型编译成单个原生可执行文件，或生成一个 C 库。权重放在二进制文件的只读段中，运行时无需另行加载模型文件。</p>

<p lang="en">For developers distributing a small model with an offline tool, aot-llm offers a different packaging option. Its README says it compiles supported quantized GGUF models into a single native executable or a C library, placing the weights in a read-only section of the binary so there is no separate model file to load at runtime.</p>

<p lang="zh-CN">单文件并不意味着不用读取权重。项目称操作系统会按需映射这些数据：权重已在页面缓存中时，从 main() 到首次前向计算约为 0.2 毫秒；冷缓存下到生成第一个 token 约需 0.6 至 0.7 秒。这是两个不同阶段的指标，不能直接比较。README 列出了受支持的模型架构，并在<a href="https://github.com/p10node/aot-llm">项目页面</a>提供编译可执行文件和 C 库的示例；这些性能数字来自项目说明，本站未运行测试。</p>

<p lang="en">A single file does not eliminate weight reads. The project says the operating system maps the data on demand: with weights already in the page cache, the first forward pass starts about 0.2 milliseconds after main(); with a cold cache, the first token takes about 0.6–0.7 seconds. Those measurements cover different stages and are not directly comparable. The <a href="https://github.com/p10node/aot-llm">project page</a> lists supported model architectures and examples for building an executable or a C library. The timing figures come from the project; we have not tested them.</p>
