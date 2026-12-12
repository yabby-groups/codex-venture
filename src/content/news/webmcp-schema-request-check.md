---
category: "coding"
summaryEn: "Use a small fixture with two sets of input alternatives to check whether constraints survive in the browser declaration, the normalized tool, and the request prepared for the model."
summaryZh: "用一份含两组输入分支的最小声明，对照浏览器声明、归一化对象和待发模型请求，定位参数约束在哪一步丢失。"
tags: ["webmcp", "gemini", "json-schema", "ai-sdk"]
titleEn: "Where did your WebMCP tool’s parameter constraints go?"
titleZh: "WebMCP 的参数约束在哪一步丢了？"
blocks: [{"kind": "notice", "text": {"en": "The code block is a standalone input for checking schema transformations in your own adapter. Run your existing request builder with it and inspect the object it prepares for the model.", "zh": "下方是一份用于检查 schema 转换的独立测试输入。将它交给现有适配层的请求构造器，再检查为模型准备的对象。"}, "title": {"en": "Where to use the fixture", "zh": "测试输入放在哪里"}}, {"code": "{\n  \"name\": \"check_route\",\n  \"description\": \"Check a route in a test catalog\",\n  \"inputSchema\": {\n    \"type\": \"object\",\n    \"properties\": {\n      \"route\": { \"oneOf\": [{ \"type\": \"string\" }, { \"type\": \"number\" }] },\n      \"cabin\": { \"anyOf\": [{ \"type\": \"string\" }, { \"type\": \"null\" }] }\n    }\n  },\n  \"outputSchema\": {\n    \"type\": \"object\",\n    \"properties\": {\n      \"available\": { \"type\": \"boolean\" }\n    }\n  }\n}", "file": "", "kind": "code", "language": "json", "title": {"en": "Test tool with input alternatives and a distinct output field", "zh": "含输入分支和独立输出字段的测试工具"}}]
type: "tutorials"
version: "GoogleChromeLabs evaluator baseline and proposed change, as reported December 11, 2026"
verified: "2026-12-12"
status: "current"
tested: false
editorial: {"score": 81, "tier": "standard", "audience": "core"}
published: "2026-12-12T12:05:44+08:00"
sources: [{"title": "Which Parts of a WebMCP Tool Schema Reach Gemini?", "url": "https://dev.to/gde/which-parts-of-a-webmcp-tool-schema-reach-gemini-3j8i"}]
---
<p lang="zh-CN">如果 WebMCP 工具声明里的 <code>route</code> 可以是字符串或数字，而模型请求里这个字段只剩 <code>{}</code>，就从适配层的转换结果查起。Raju Dandigam 在 Google Developer Experts 发布的记录里，用同一份合成测试输入对照 GoogleChromeLabs evaluator 的上游基线和拟议改动。两个版本都在 AI SDK 路径上丢掉了相同的嵌套输入分支。<a href="https://dev.to/gde/which-parts-of-a-webmcp-tool-schema-reach-gemini-3j8i">Dandigam 的原文</a></p>

<p lang="en">If a WebMCP tool declares that <code>route</code> can be a string or a number, but the model request has only <code>{}</code> for that field, inspect what the adapter produces at each step. Writing for Google Developer Experts, Raju Dandigam fed the same synthetic fixture to the upstream GoogleChromeLabs evaluator and a proposed change. Both builds dropped the same nested input alternatives on the AI SDK path. <a href="https://dev.to/gde/which-parts-of-a-webmcp-tool-schema-reach-gemini-3j8i">Dandigam’s original write-up</a></p>

<p lang="zh-CN">用文末的最小声明做对照。先保存浏览器工具的原始声明，再保存归一化之后的工具对象，最后截取发出前的模型请求。归一化是把浏览器提供的声明转成评估器内部使用的形状。对照三份对象时，沿 <code>properties.route.oneOf</code> 和 <code>properties.cabin.anyOf</code> 检查各自的两个分支，记下它们最早在哪一步消失。<code>oneOf</code> 要求恰好匹配一个分支，<code>anyOf</code> 要求至少匹配一个。只检查 <code>route</code> 这个属性名是否还在，会漏掉字段仍在、约束已丢的情况。</p>

<p lang="en">Use the minimal declaration below as a comparison fixture. Save the original browser tool declaration, the normalized tool object, and the model request just before it’s sent. Normalization converts the browser declaration into the evaluator’s internal shape. Compare both branches at <code>properties.route.oneOf</code> and <code>properties.cabin.anyOf</code> across the three captures and note where they first disappear. <code>oneOf</code> requires exactly one branch to match, while <code>anyOf</code> requires at least one. A check for the <code>route</code> key alone misses the case where the field survives but its constraints are gone.</p>

<p lang="zh-CN">把输出检查单列一条断言。在归一化对象里确认 <code>outputSchema.properties.available.type</code> 仍为 <code>boolean</code>，再单独检查模型请求里的输入分支。Dandigam 的提案在归一化时保留可选的输出 schema，并让被移除的输入路径可见。原文的观察止于请求构造，模型实际会选什么参数仍需另测。</p>

<p lang="en">Give the output its own assertion. Check that <code>outputSchema.properties.available.type</code> stays <code>boolean</code> in the normalized object, then separately check the input alternatives in the model request. Dandigam’s proposal carried the optional output schema through normalization and surfaced the paths of removed input constraints. His comparison stopped at request construction. The arguments a live model would choose remain a separate test.</p>
