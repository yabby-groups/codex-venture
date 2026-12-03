---
category: "image"
summaryEn: "A failed write when browser storage is full now leaves other workflow drafts intact. If ComfyUI warns that a draft failed to save, save the workflow manually before refreshing."
summaryZh: "浏览器存储写满后，一次失败的写入不会再连带删掉其他工作流草稿。看到保存失败提示时，先手动保存工作流再刷新。"
tags: ["comfyui"]
titleEn: "ComfyUI Frontend 1.59.18 drops the 32-draft limit"
titleZh: "ComfyUI Frontend 1.59.18 取消 32 份草稿上限"
editorial: {"score": 81, "tier": "standard", "audience": "core"}
published: "2026-12-03T12:00:59+08:00"
sources: [{"title": "v1.59.18", "url": "https://github.com/Comfy-Org/ComfyUI_frontend/releases/tag/v1.59.18"}, {"title": "Targeted research", "url": "https://github.com/Comfy-Org/ComfyUI_frontend/pull/24649"}]
---
<p lang="zh-CN">ComfyUI Frontend 1.59.18 取消了 32 份工作流草稿的数量上限。此前，攒到上限时，保存一份草稿可能挤掉另一份工作流的旧草稿。12 月 2 日发布的这个补丁将 @christian-byrne 的修复带到 <code>core/1.59</code> 分支。使用 ComfyUI Desktop 或本地 Agent 的创作者，可以先核对实际加载的前端版本。<a href="https://github.com/Comfy-Org/ComfyUI_frontend/releases/tag/v1.59.18">发布说明</a></p>

<p lang="en">ComfyUI Frontend 1.59.18 removes the 32-draft limit. Previously, saving a draft at that limit could evict the oldest draft, potentially from a different workflow. The December 2 release brings @christian-byrne’s fix to the <code>core/1.59</code> branch. If you use ComfyUI Desktop or a local agent, check which frontend version it actually loads. <a href="https://github.com/Comfy-Org/ComfyUI_frontend/releases/tag/v1.59.18">Release notes</a></p>

<p lang="zh-CN">浏览器的存储配额仍然决定能存多少草稿。按合并记录，草稿内容因配额不足而写入失败时，前端会保留其他草稿，也不会因此停掉本次会话后续的草稿保存。如果草稿内容写入成功、只有索引写入失败，前端会恢复该草稿上一次保存的内容。<a href="https://github.com/Comfy-Org/ComfyUI_frontend/pull/24649">修复记录</a></p>

<p lang="en">Browser storage quota still limits how many drafts you can keep. According to the merged change, if a quota error blocks a write to the draft contents, the frontend keeps other drafts and leaves draft saving enabled for the rest of the session. If the contents are written but the index update fails, the frontend restores the previous contents of that draft. <a href="https://github.com/Comfy-Org/ComfyUI_frontend/pull/24649">Merged pull request</a></p>

<p lang="zh-CN">看到草稿保存失败的提示时，先手动保存工作流，再刷新或关闭页面。修复保护的是已经存下来的内容。刷新后能恢复哪些编辑，取决于最后一次成功写入的草稿。这次更新也无法找回升级前已被自动删除的草稿。</p>

<p lang="en">If you see a draft-save warning, manually save the workflow before refreshing or closing the page. The fix protects drafts that are still in storage. Any edits you recover after a refresh depend on the last successful draft write. Drafts evicted before the upgrade are already gone from the draft store.</p>
