---
category: "agents"
summaryEn: "Browser Use 1.0.9 requests Claude prompt caching on OpenRouter and Bedrock. Check cache reads on later steps to see whether a repeated prompt prefix was reused."
summaryZh: "Browser Use 1.0.9 开始为经 OpenRouter 和 Bedrock 调用的 Claude 请求提示词缓存。查看后续步骤的缓存读取量，就能判断重复前缀是否被复用。"
tags: ["browser-use", "claude", "openrouter", "bedrock", "prompt-caching"]
titleEn: "Browser Use 1.0.9 requests Claude prompt caching on OpenRouter and Bedrock"
titleZh: "Browser Use 1.0.9 为 OpenRouter 和 Bedrock 上的 Claude 请求提示词缓存"
editorial: {"score": 68, "tier": "standard", "audience": "core"}
published: "2026-11-29T08:09:32+08:00"
sources: [{"title": "browser-use 1.0.9", "url": "https://github.com/browser-use/browser-use/releases/tag/1.0.9"}, {"title": "Targeted research", "url": "https://github.com/browser-use/browser-use/pull/6546"}]
---
<p lang="zh-CN">2026 年 11 月 26 日，Browser Use 将 Claude 的提示词缓存修复合入主分支，并在 1.0.9 版收录这项改动。此前，构建 Agent 时只有直连 Anthropic 的路径会自动请求缓存。经 OpenRouter 或 Bedrock 调用同一个 Claude 多步任务时，系统提示、工具定义和历史消息里的重复前缀可能在每一步都按普通输入处理。<a href="https://github.com/browser-use/browser-use/pull/6546">合并记录 #6546</a></p>

<p lang="en">On November 26, 2026, Browser Use merged a fix for Claude prompt caching and included it in version 1.0.9. Previously, the agent builder automatically requested caching only on the direct Anthropic route. Running the same multi-step Claude task through OpenRouter or Bedrock could cause the repeated prefix in system prompts, tool definitions, and message history to be processed as regular input at every step. <a href="https://github.com/browser-use/browser-use/pull/6546">Merged PR #6546</a></p>

<p lang="zh-CN">这次修复为 OpenRouter 上的 Claude 请求缓存断点，也为 Bedrock 上的 Claude 请求缓存点。指向 OpenRouter 的 ChatOpenAI 配置改用 Pydantic AI 的 OpenRouter 适配器，让请求能携带缓存控制字段。调用方显式设置的缓存选项优先。<a href="https://github.com/browser-use/browser-use/pull/6546">实现说明</a></p>

<p lang="en">The fix requests cache breakpoints for Claude on OpenRouter and cache points for Claude on Bedrock. ChatOpenAI configurations pointed at OpenRouter now use Pydantic AI’s OpenRouter adapter, which can send cache-control fields. Explicit cache settings from the caller take precedence. <a href="https://github.com/browser-use/browser-use/pull/6546">Implementation notes</a></p>

<p lang="zh-CN">排查输入费用时，可以固定模型、接入路径和提示词前缀，逐步查看服务商返回的缓存写入和读取用量。写入说明服务商记录了缓存创建，后续步骤的读取量才显示有多少输入实际复用了缓存。1.0.9 的发布说明注明，Bedrock 在发布时的验证范围限于单元测试。<a href="https://github.com/browser-use/browser-use/releases/tag/1.0.9">1.0.9 发布说明</a></p>

<p lang="en">When investigating input costs, hold the model, provider route, and prompt prefix constant, then check the provider’s cache writes and reads at each step. A write records cache creation. Reads on later steps show how much input actually came from the cache. The 1.0.9 release notes say Bedrock verification at release was limited to unit tests. <a href="https://github.com/browser-use/browser-use/releases/tag/1.0.9">1.0.9 release notes</a></p>
