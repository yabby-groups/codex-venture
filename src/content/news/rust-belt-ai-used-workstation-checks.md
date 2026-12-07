---
category: "open-source"
summaryEn: "Mark’s Rust Belt AI draft turns a secondhand inference build into four checks you can make before buying, from power connectors to airflow."
summaryZh: "Rust Belt AI 的装机草稿给出了买二手推理硬件前值得核对的四处细节，涵盖供电、散热、BIOS 和显示输出。"
tags: ["local-inference", "used-hardware", "tesla"]
titleEn: "Four checks before pairing a used workstation with a Tesla GPU"
titleZh: "二手工作站配 Tesla 显卡，下单前先查这四处"
blocks: [{"kind": "notice", "text": {"en": "Mark distinguishes between his own measurements, single-source community reports and unverified claims. The prices and benchmarks are snapshots from August to November 2026.", "zh": "Mark 把资料分为作者实测、社区单源报告和未核实三类。报价与跑分是 2026 年 8 月至 11 月的快照。"}, "title": {"en": "How to read the prices and benchmarks", "zh": "怎么看报价与跑分"}}]
type: "open-source"
version: "Rust Belt AI v0.1 draft"
verified: "2026-12-08"
status: "current"
tested: false
project: "e28103ee80afb135d58d26a40cadc928027ece357c60a9d9e648cdeeaa9c069f"
editorial: {"score": 76, "tier": "standard", "audience": "core"}
published: "2026-12-08T00:00:41+08:00"
sources: [{"title": "mark330titans-create/rust-belt-ai", "url": "https://github.com/mark330titans-create/rust-belt-ai"}]
---
<p lang="zh-CN">买二手工作站配 Tesla 数据中心卡，先把商品页上的工作站型号、电源和显卡对起来。Mark 在 Rust Belt AI v0.1 草稿里把装机踩过的坑列了出来，包括专用供电接口和被动散热。下单前可以让卖家拍清电源接头。若看中的是被动散热卡，还要确认机箱能否让风穿过显卡散热器。</p>

<p lang="en">Before buying a used workstation and a Tesla data-center GPU, check the exact workstation model, power supply and card together. In the Rust Belt AI v0.1 draft, Mark documents pitfalls from his build, including proprietary power connectors and passive cooling. Ask the seller for a clear photo of the power connector. For a passively cooled card, check whether the case can push air through its heatsink.</p>

<p lang="zh-CN">再核对主板 BIOS 是否提供 Above 4G Decoding。这项设置关系到系统能否把 PCIe 设备的地址空间分配到 4 GB 以上。若选中的卡没有视频输出，也要提前确认装机时从哪里接显示器。草稿覆盖 DDR3 时代的工作站和服务器，本站依据项目文档整理这份清单，具体硬件组合仍需逐台核对。<a href="https://github.com/mark330titans-create/rust-belt-ai">Rust Belt AI 项目</a></p>

<p lang="en">Check the motherboard BIOS for Above 4G Decoding, which lets the system map PCIe devices into address space above 4 GB. If the card lacks video output, confirm where you’ll connect a monitor during setup. The draft covers DDR3-era workstations and servers. This checklist comes from the project documentation, and compatibility still depends on the exact hardware. <a href="https://github.com/mark330titans-create/rust-belt-ai">Rust Belt AI project</a></p>
