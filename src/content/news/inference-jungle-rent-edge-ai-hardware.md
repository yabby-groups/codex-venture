---
category: "coding"
summaryEn: "Inference Jungle lists the DEEPX M1 on both Raspberry Pi 5 and Intel N150, with hourly rentals for trying your model before buying hardware."
summaryZh: "Inference Jungle 按小时出租预装厂商 SDK 的边缘 AI 真机。选同款加速器的两套主机，可以先试模型转换和部署。"
tags: ["edge-ai", "raspberry-pi", "hardware"]
titleEn: "Rent a Pi and an Intel N150 to try the same AI accelerator"
titleZh: "买加速板前，租台树莓派和 N150 试同一款加速器"
blocks: [{"kind": "notice", "text": {"en": "The December 4 catalog listed these rentable setups at $0.10 per hour. The provider requires membership and a credit top-up, with top-ups starting at $1. Jetson Orin Nano Super and Orin NX 16GB were on the waitlist.", "zh": "12 月 4 日目录中，上述可租配置标价每小时 0.10 美元。平台要求会员和余额充值，最低充值 1 美元。Jetson Orin Nano Super 和 Orin NX 16GB 当时仍在候补名单。"}, "title": {"en": "Hourly pricing and availability", "zh": "租用价格和可用性"}}]
type: "insights"
version: "Provider catalog as of 2026-12-04"
verified: "2026-12-05"
status: "current"
tested: false
editorial: {"score": 78, "tier": "standard", "audience": "core"}
published: "2026-12-05T04:02:02+08:00"
sources: [{"title": "Show HN: Rent Raspberry Pi 5 and Intel N150 systems with AI accelerators hourly", "url": "https://inferencejungle.com/"}]
---
<p lang="zh-CN">想知道同一款 DEEPX M1 加速器在树莓派和 Intel 主机上能不能跑通自己的模型，可以先各租一台真机。Inference Jungle 的设备目录列出了搭配 DEEPX M1 的 Raspberry Pi 5（4 GB 内存）和 Intel N150 迷你主机（12 GB 内存）。这两台适合查同一加速器在 Arm 和 x86 主机上的部署差异，内存也不同，比较结果要按整套配置来读。<a href="https://inferencejungle.com/">设备目录</a></p>

<p lang="en">If you want to know whether your model will run on a DEEPX M1 attached to a Raspberry Pi or an Intel host, Inference Jungle lists both setups for rent: a Raspberry Pi 5 with 4 GB of RAM and an Intel N150 mini PC with 12 GB. Use the pair to check deployment on Arm and x86 with the same accelerator. RAM varies too, so interpret the results as a comparison of complete setups. <a href="https://inferencejungle.com/">Hardware catalog</a></p>

<p lang="zh-CN">如果已经选定 N150，目录还有一台同样配 12 GB 内存、改用 Axelera Metis 的配置，适合比较两款加速器的部署流程。按平台说明，租用后用 SSH 密钥登录，厂商 SDK 已预装。可以先确认自己的模型能否转换，再跑一组代表性输入，最后决定哪套值得买。本文依据服务方目录，未租机或测量性能。</p>

<p lang="en">If you’ve settled on the N150, the catalog also lists a 12 GB configuration with an Axelera Metis, giving you two accelerator deployment paths on the same host platform. The provider says you sign in with an SSH key and the vendor SDK comes preinstalled. Start by checking whether your model converts, then run representative inputs before choosing a setup to buy. This write-up uses the provider’s catalog, without renting a device or benchmarking it.</p>
