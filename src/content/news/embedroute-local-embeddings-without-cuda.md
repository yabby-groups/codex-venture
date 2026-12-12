---
category: "open-source"
summaryEn: "EmbedRoute documents an OpenAI-compatible embeddings endpoint for Vulkan, Metal, and DX12. Check the backend, model, and vector dimensions before pointing an existing search client at it."
summaryZh: "EmbedRoute 给 Vulkan、Metal 和 DX12 提供 OpenAI 兼容的向量接口。给现有搜索应用换端点前，可以先核对后端、模型和向量维度。"
tags: ["embeddings", "semantic-search", "rust", "local-inference"]
titleEn: "EmbedRoute offers existing search clients a local GPU endpoint without CUDA"
titleZh: "EmbedRoute 让现有语义搜索客户端接上本地 GPU，无需 CUDA"
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2026-12-12T18:00:37+08:00"
sources: [{"title": "Priyanshu-Aggarwal8/EmbedRoute", "url": "https://github.com/Priyanshu-Aggarwal8/EmbedRoute"}]
---
<p lang="zh-CN">手头的语义搜索代码如果已经用 OpenAI 客户端请求向量，EmbedRoute 的 README 给出了一条本地接入路径。客户端可以指向这个用 Rust 和 WGSL 编写的服务，请求标准向量或 Base64 编码的向量。项目列出的 GPU 后端有 Vulkan、Metal 和 DX12。<a href="https://github.com/Priyanshu-Aggarwal8/EmbedRoute">EmbedRoute 项目仓库</a></p>

<p lang="en">If your search app already requests embeddings through an OpenAI client, the EmbedRoute README documents a local endpoint for it. The Rust and WGSL server accepts requests for embeddings in the standard response format or as Base64. The project lists Vulkan, Metal, and DX12 GPU backends. <a href="https://github.com/Priyanshu-Aggarwal8/EmbedRoute">EmbedRoute repository</a></p>

<p lang="zh-CN">试接前先查本机可用的后端和要加载的模型。README 列出 BERT、RoBERTa、XLM-RoBERTa、Nomic 和 ModernBERT 等模型族，也展示了用 dimensions 参数请求指定维度的方式。如果应用已有向量索引，先用一条请求核对返回维度和索引要求。继续使用旧索引时，还要确认查询向量来自同一个嵌入模型。平台和接口支持来自项目文档，实际吞吐量要在目标设备上测。</p>

<p lang="en">Before switching endpoints, check which backend your machine can use and whether the server supports the model you want to load. The README lists families including BERT, RoBERTa, XLM-RoBERTa, Nomic, and ModernBERT. It also shows how to request an output size with the dimensions parameter. If you already have a vector index, send a sample request to check that the output has the expected dimensions. Reusing the index also calls for checking that the query vectors come from the same embedding model. Platform and API support are documented by the project. Throughput is something to measure on the target device.</p>
