---
category: "open-source"
summaryEn: "A benchmark on a 4 GB laptop GPU found that Ollama led on models both engines could run. The author measured the wait for the first token separately from generation speed."
summaryZh: "在一台 4 GB 显卡笔记本上，Ollama 在双方都能运行的模型上领先。作者把首字等待和出字后的生成速度分开测量。"
tags: ["ollama", "magnitude", "radeon-rx-560x"]
titleEn: "Ollama led on one 4 GB RX 560X laptop, but fresh prompts still missed the five-second target"
titleZh: "一台 4 GB RX 560X 笔记本上，Ollama 领先，新提示词首字仍超过 5 秒"
editorial: {"score": 83, "tier": "standard", "audience": "core"}
published: "2026-12-12T16:00:24+08:00"
sources: [{"title": "PalomoAn/low-vram-llm-bench", "url": "https://github.com/PalomoAn/low-vram-llm-bench"}]
---
<p lang="zh-CN">在一台配有 4 GB Radeon RX 560X 的笔记本上，PalomoAn 报告称，Ollama 在两款引擎都能运行的模型上表现优于 Magnitude。给出一条新提示词时，受测模型都没能在作者设定的 5 秒内吐出首个 token。对想把旧笔记本用作本地助手的人，这段等待每次发出新提示词时都值得单独测。</p>

<p lang="en">On a laptop with a 4 GB Radeon RX 560X, PalomoAn reports that Ollama performed better than Magnitude on every model both engines could run. With a fresh prompt, none of the tested models met the author’s five-second time-to-first-token target. If you want to use an old laptop as a local assistant, that initial wait is worth measuring on its own.</p>

<p lang="zh-CN">这组测试把 GPU 功耗上限设为 35 W，并关闭思考模式。双引擎对照中有一组使用相同的 Qwen3.5 4B UD-IQ3_XXS GGUF。作者还把约 1,500 token 上下文中的生成门槛设为每秒至少 8 token。自己比较引擎时，可以沿用同一模型文件和同一条提示词，分别记录多久出第一个 token、出字后每秒生成多少 token，再按自己的使用场景定门槛。</p>

<p lang="en">The tests capped GPU power at 35 W and disabled thinking mode. One head-to-head comparison used the same Qwen3.5 4B UD-IQ3_XXS GGUF file on both engines. The author also set a minimum generation rate of eight tokens per second at a context length of about 1,500 tokens. To compare engines on your own machine, keep the model file and prompt fixed, measure the initial wait and the generation rate separately, and set targets for how you plan to use the model.</p>

<p lang="zh-CN">结果来自作者的一台机器，16 道编程题也各只跑了一次。这篇报道依据项目文档，未复跑测试。<a href="https://github.com/PalomoAn/low-vram-llm-bench">查看项目与测试记录</a>。</p>

<p lang="en">The results come from one machine, with a single attempt on each of 16 coding tasks. This account is based on the project documentation. We did not rerun the tests. <a href="https://github.com/PalomoAn/low-vram-llm-bench">Project and benchmark records</a>.</p>
