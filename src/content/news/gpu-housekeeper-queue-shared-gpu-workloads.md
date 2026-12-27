---
category: "open-source"
summaryEn: "GPU Housekeeper describes a queue and capacity checks for competing local AI workloads, while leaving model installation to the user."
summaryZh: "GPU Housekeeper 提供面向本地 AI 工作负载的排队和容量检查；模型仍需用户自行安装。"
tags: ["gpu", "local-inference", "scheduling"]
titleEn: "GPU Housekeeper queues competing local AI jobs"
titleZh: "GPU Housekeeper 让争抢显卡的本地 AI 任务先排队"
editorial: {"score": 64, "tier": "standard", "audience": "core"}
published: "2026-12-27T14:00:27+08:00"
sources: [{"title": "AndriiZvorygin/gpu-housekeeper", "url": "https://github.com/AndriiZvorygin/gpu-housekeeper"}]
---
<p lang="zh-CN">同一台机器上的 Ollama 和 ComfyUI 都要用显卡时，GPU Housekeeper 的目标是让任务先排队，再按设备容量安排运行。项目 README 将它描述为主机侧 GPU 资源管理器：记录 GPU 任务、检查容量、管理模型驻留，并可跨机器路由任务。</p>

<p lang="en">When Ollama and ComfyUI compete for the same GPU, GPU Housekeeper aims to queue their work and admit jobs according to device capacity. Its README describes a host-side resource manager that records GPU duties, checks capacity, manages model residency and routes jobs across machines.</p>

<p lang="zh-CN">模型仍要由用户先安装到对应运行时：README 明确说 Housekeeper 默认不会下载模型。项目采用 Python 标准库和 Apache 2.0 许可证；上述能力来自项目方文档，本站尚未运行验证。需要管理多应用显卡争用的读者可以从<a href="https://github.com/AndriiZvorygin/gpu-housekeeper">项目仓库</a>了解配置。</p>

<p lang="en">Users still need to install models in their respective runtimes: the README says Housekeeper does not download them by default. The project uses Python’s standard library and is licensed under Apache 2.0. These capabilities are documented by the project and have not been tested by our editors. Readers managing competing GPU workloads can consult the <a href="https://github.com/AndriiZvorygin/gpu-housekeeper">repository</a> for configuration.</p>
