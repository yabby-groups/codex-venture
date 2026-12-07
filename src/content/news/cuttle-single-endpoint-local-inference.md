---
category: "open-source"
summaryEn: "Cuttle puts an OpenAI-compatible endpoint in front of existing backends such as Ollama and LM Studio, so clients can use one address across multiple inference machines."
summaryZh: "Cuttle 为 Ollama、LM Studio 等现有后端提供统一的 OpenAI 兼容入口，让聊天客户端只需配置一个服务地址。"
tags: ["local-inference", "ollama", "lm-studio"]
titleEn: "Cuttle gives Ollama and LM Studio a shared endpoint"
titleZh: "Cuttle 给 Ollama 和 LM Studio 提供同一个客户端入口"
editorial: {"score": 70, "tier": "standard", "audience": "core"}
published: "2026-12-08T02:00:37+08:00"
sources: [{"title": "saman-mb/cuttle", "url": "https://github.com/saman-mb/cuttle"}]
---
<p lang="zh-CN">一台家用电脑跑 Ollama，另一台跑 LM Studio，聊天客户端可以把请求都交给 Cuttle。按项目说明，Cuttle 接入已经运行的推理后端，对客户端提供一个 OpenAI 兼容入口，文档给出的本机地址是 <code>http://localhost:4000/v1</code>。模型仍由各自的后端运行。</p>

<p lang="en">If one home computer runs Ollama and another runs LM Studio, a chat client can send its requests to Cuttle. The project describes a single OpenAI-compatible endpoint for existing inference backends and gives <code>http://localhost:4000/v1</code> as the local address. The backends still run the models.</p>

<p lang="zh-CN">项目也列出了 vLLM 和 llama.cpp，并提供 <code>auto</code> 模型选项，把选择模型的工作交给 Cuttle。这样，增加一台推理机时，可以把后端加到 Cuttle，由客户端继续使用原来的入口。现有文档摘录没有交代自动选路的规则，本稿也未实测跨机器调用。<a href="https://github.com/saman-mb/cuttle">项目仓库</a></p>

<p lang="en">The project also lists vLLM and llama.cpp and offers an <code>auto</code> model option that lets Cuttle choose the model. With this setup, you can add another inference machine behind Cuttle and keep the same endpoint in your client. The available documentation doesn't specify the routing rules, and cross-machine requests were not tested for this article. <a href="https://github.com/saman-mb/cuttle">Project repository</a></p>
