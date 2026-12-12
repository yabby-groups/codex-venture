---
category: "open-source"
summaryEn: "Ollama v0.40.22 can reuse a long chat’s saved computation after a restart. The feature applies to MLX, with a 24-hour idle expiry and a disk-space cap by default."
summaryZh: "Ollama v0.40.22 让 MLX 用户在重启后接着算上次的长对话。检查点默认闲置 24 小时后过期，磁盘占用也有上限。"
tags: ["ollama", "mlx", "local-inference"]
titleEn: "Ollama can resume long MLX chats after a restart"
titleZh: "Ollama 重启后能接着算长对话，MLX 缓存默认留多久？"
editorial: {"score": 79, "tier": "standard", "audience": "core"}
published: "2026-12-13T02:00:32+08:00"
sources: [{"title": "v0.40.22", "url": "https://github.com/ollama/ollama/releases/tag/v0.40.22"}]
---
<p lang="zh-CN">Ollama 在 2026 年 12 月 5 日发布的 v0.40.22 中，为 MLX 运行时加入了自动会话分页。它把闲置对话的计算状态存到磁盘。卸载模型、切换模型或重启 Ollama 后，只要检查点仍在，回到长对话时就能从上次保存的位置接着算，省去重新处理此前提示的时间。</p>

<p lang="en">Ollama v0.40.22, released December 5, 2026, adds automatic conversation paging to the MLX runtime. It saves idle conversations’ computation state to disk. If the checkpoint is still available when you return after unloading a model, switching models, or restarting Ollama, the runtime can resume from that checkpoint and skip reprocessing the earlier prompt.</p>

<p lang="zh-CN">默认情况下，闲置会话的缓存 24 小时后过期。缓存最多占文件系统容量的 10%，同时至少留出 5% 的空闲空间。如果你常在同一天切回长对话，可以先沿用默认设置。磁盘吃紧时，可以调低占用上限、缩短保留时间、改存储位置，或关掉会话分页。<a href="https://github.com/ollama/ollama/releases/tag/v0.40.22">Ollama 发布说明</a></p>

<p lang="en">By default, cached conversations expire after 24 hours of inactivity. The cache can use up to 10% of the filesystem while leaving at least 5% free. If you often return to long chats within the same day, the defaults are a reasonable starting point. If disk space is tight, you can lower the cap, shorten retention, move the cache, or turn paging off. <a href="https://github.com/ollama/ollama/releases/tag/v0.40.22">Ollama release notes</a></p>
