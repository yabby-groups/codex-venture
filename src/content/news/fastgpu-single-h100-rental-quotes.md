---
category: "models"
summaryEn: "FastGPU’s public dataset shows the minimum GPU count beside the hourly price. Use that field to shortlist offers for a single-GPU run, then check the provider’s terms."
summaryZh: "FastGPU 的公开数据把最低起租卡数和每小时时价放在同一张表里。先用卡数筛出单卡候选，再到供应商页面核价。"
tags: ["fastgpu", "h100", "gpu-pricing", "datasets"]
titleEn: "Renting one H100? Check the minimum GPU count before the hourly rate"
titleZh: "只租一张 H100，先看最低起租卡数"
type: "resources"
version: "FastGPU current subset and dataset card reviewed 2026-12-02"
verified: "2026-12-04"
status: "current"
tested: false
editorial: {"score": 72, "tier": "standard", "audience": "core"}
published: "2026-12-04T08:00:07+08:00"
sources: [{"title": "fastgpu/cloud-gpu-prices", "url": "https://huggingface.co/datasets/fastgpu/cloud-gpu-prices"}]
---
<p lang="zh-CN">准备只租一张 H100 时，先在 FastGPU 的 <code>current</code> 表按型号筛出 H100，再把 <code>min_gpu_count</code> 限为 1。这个字段是最低起租卡数。先用它缩小范围，再按美元时价 <code>price_usd_hr</code> 排序，多卡起租的报价就不会混进单卡候选。<a href="https://huggingface.co/datasets/fastgpu/cloud-gpu-prices">Hugging Face 数据查看器</a></p>

<p lang="en">If you’re renting one H100, filter FastGPU’s <code>current</code> table to that GPU model and set <code>min_gpu_count</code> to 1. That field is the minimum rental quantity. Apply the filter before sorting by <code>price_usd_hr</code> to keep offers that require multiple GPUs out of your shortlist. <a href="https://huggingface.co/datasets/fastgpu/cloud-gpu-prices">Hugging Face dataset viewer</a></p>

<p lang="zh-CN">比价时再核对地区、报价类型和抓取时间。选出候选后，沿 <code>source_url</code> 回供应商页面确认当前库存、价格和结账条件。FastGPU 的数据卡将这份数据标为 CC BY 4.0，引用时需注明来源。</p>

<p lang="en">Check the region, offer type, and fetch time before comparing prices. For each shortlisted offer, follow <code>source_url</code> to confirm current stock, pricing, and checkout terms with the provider. FastGPU lists the dataset under CC BY 4.0, which requires attribution.</p>
