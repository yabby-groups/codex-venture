---
category: "open-source"
summaryEn: "Prism’s prerecorded browser demos show model inference paths; its general-purpose proxy exposes a narrower set of timing and probability data."
summaryZh: "Prism 用预录演示展示模型推理路径；连接通用本地服务时，代理提供的数据范围更窄。"
tags: ["prism", "inference", "visualization", "local-models"]
titleEn: "Watch token routes in Prism, then connect a local model"
titleZh: "先看 token 如何走过模型，再用 Prism 接入本地服务"
type: "open-source"
version: "README verified 2026-12-17"
verified: "2026-12-18"
status: "current"
tested: false
project: "7e5a5fead1e3074d78d05c7c139a8eed595ad7b7f5f21bb1eeeab1a1ca2d59f3"
editorial: {"score": 76, "tier": "standard", "audience": "core"}
published: "2026-12-18T04:00:08+08:00"
sources: [{"title": "axel-labs-inc/prism", "url": "https://github.com/axel-labs-inc/prism"}]
---
<p lang="zh-CN">想看看模型生成每个 token 时经过了哪些路径？Axel Labs 的 <a href="https://github.com/axel-labs-inc/prism">Prism</a> 提供浏览器中的 3D 推理数据视图。项目 README 链接了 Qwen 和 DeepSeek 的预录演示，并称这些轨迹可以展示路由、注意力和逐层预测等内部数据。</p>

<p lang="en">Want to see the paths a model takes as it generates each token? Axel Labs’ <a href="https://github.com/axel-labs-inc/prism">Prism</a> presents inference telemetry in a 3D browser view. Its README links to prerecorded Qwen and DeepSeek demos and says those traces can show internal data such as routing, attention and predictions across layers.</p>

<p lang="zh-CN">项目也提供代理，用于连接 Ollama 等兼容 OpenAI 接口的服务，无需修改推理引擎。README 对这种接入方式列出的数据是 token 时间、吞吐量和前五个候选 token 的对数概率；不要据此期待它自动提供预录演示中的全部内部细节。项目采用 MIT 许可，以上为文档介绍，未经运行验证。</p>

<p lang="en">The project also provides a proxy for OpenAI-compatible services such as Ollama, without requiring changes to the inference engine. For that connection, the README lists token timing, throughput and log probabilities for the top five candidate tokens; it does not establish that the proxy automatically supplies every internal detail in the prerecorded demos. Prism is MIT-licensed. This description is based on its documentation, not a hands-on test.</p>
