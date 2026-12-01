---
titleZh: Ollama 和 LM Studio 都能接 OpenAI 客户端，先试你用的那个端点
titleEn: Ollama and LM Studio both take OpenAI clients. Test the endpoint you use
summaryZh: 换本地模型服务前，给两边发同一个短请求，看看现有客户端能不能读出回答。
summaryEn: Send one short request to both local servers and check whether your
  existing client can parse the reply before you switch.
type: comparisons
category: models
published: "2026-11-24T22:00:00+08:00"
verified: "2026-11-24"
version: Current API documentation
status: current
tested: false
tags:
  - local-inference
  - apple-silicon
sources:
  - title: Ollama OpenAI compatibility
    url: https://docs.ollama.com/api/openai-compatibility
  - title: Choosing between Ollama and LM Studio for a local API
    url: https://lmstudio.ai/docs/developer/openai-compat
  - title: Ollama native API
    url: https://docs.ollama.com/api/introduction
  - title: Ollama macOS documentation
    url: https://docs.ollama.com/macos
updated: "2026-12-01"
blocks:
  - kind: notice
    text:
      en: The OpenAI Python client requires an api_key value. Ollama ignores that
        value on its local server, and its documentation uses the placeholder
        ollama. For LM Studio, follow your server’s authentication settings.
      zh: OpenAI Python 客户端要求填写 api_key。Ollama 本地服务会忽略这个值，文档示例填的是占位值 ollama。LM Studio
        则按你自己的服务鉴权设置配置。
    title:
      en: If your SDK asks for a key
      zh: 客户端要求填写密钥时
---
<p lang="zh-CN">先看现有脚本实际调用哪个端点。如果它发的是 <code>POST /v1/chat/completions</code>，就在 Ollama 和 LM Studio 上各发一次「用一句话打个招呼」。保持消息和请求选项一致，分别填入两边可用的本地模型标识。成功的标准是现有客户端能读出 <code>choices[0].message.content</code> 里的文本。</p>

<p lang="en">Start with the endpoint your script actually calls. If it sends <code>POST /v1/chat/completions</code>, ask both Ollama and LM Studio to “Say hello in one sentence.” Keep the message and request options the same, and use a local model ID available on each server. The check passes when your existing client can read the text from <code>choices[0].message.content</code>.</p>

<p lang="zh-CN">启动本地服务并准备好模型后，把客户端基地址设为 <code>http://localhost:11434/v1</code>（Ollama）或 <code>http://localhost:1234/v1</code>（LM Studio 文档示例，端口以你的设置为准）。若连不上，先查服务和端口。若服务拒绝请求，再查模型标识、鉴权和请求字段。把基地址和模型标识留在配置里，方便切回原服务。<a href="https://docs.ollama.com/api/openai-compatibility">Ollama 兼容接口</a> · <a href="https://lmstudio.ai/docs/developer/openai-compat">LM Studio 兼容接口</a></p>

<p lang="en">With the local server running and a model ready, set the client’s base URL to <code>http://localhost:11434/v1</code> for Ollama or <code>http://localhost:1234/v1</code> for LM Studio. The LM Studio docs use port 1234 as an example, so use the port you configured. If the connection fails, check the server and port first. If the server rejects the request, check the model ID, authentication and request fields. Keep the base URL and model ID in configuration so you can switch back easily. <a href="https://docs.ollama.com/api/openai-compatibility">Ollama compatibility</a> · <a href="https://lmstudio.ai/docs/developer/openai-compat">LM Studio compatibility</a></p>

<p lang="zh-CN">脚本用 <code>POST /v1/responses</code>，就把小测试发到这个端点。两份文档都列了它。业务依赖流式输出时，再用实际客户端核对分段格式和结束条件。单条短请求的结果只覆盖当次使用的端点、字段和读回方式。已有脚本如果调用的是 Ollama 原生的 <code>/api/chat</code>，切换服务前得先检查请求和解析代码。<a href="https://docs.ollama.com/api/introduction">Ollama 原生 API</a></p>

<p lang="en">If the script uses <code>POST /v1/responses</code>, send your small test there. Both projects document that endpoint. If your application streams, also check the chunks and how your client detects the end of the stream. A short request covers only the endpoint, fields and response handling it exercises. If your script calls Ollama’s native <code>/api/chat</code>, review the request and parsing code before switching servers. <a href="https://docs.ollama.com/api/introduction">Ollama native API</a></p>
