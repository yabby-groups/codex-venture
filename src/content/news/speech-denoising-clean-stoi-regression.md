---
category: "audio"
summaryEn: "A denoiser that cut mains hum by 20.9 dB also damaged clean speech. Use STOI and a clean reference to check what a change in settings does to intelligibility."
summaryZh: "一款降噪器压低了 20.9 dB 的电源嗡声，也损伤了干净语音。用干净原声和 STOI 检查更换降噪设置后，台词是否更难听清。"
tags: ["speech", "denoising", "stoi"]
titleEn: "Add a clean-speech regression test to your denoising workflow"
titleZh: "给语音降噪加一条干净录音回归测试"
type: "workflows"
version: "STOI regression workflow based on the November 30, 2026 author report"
verified: "2026-12-01"
status: "current"
tested: false
editorial: {"score": 86, "tier": "featured", "audience": "core"}
published: "2026-12-01T12:04:32+08:00"
sources: [{"title": "I measured my denoiser with STOI instead of dB, and the first version was making audio worse", "url": "https://dev.to/gem3match/i-measured-my-denoiser-with-stoi-instead-of-db-and-the-first-version-was-making-audio-worse-4np6"}]
---
<p lang="zh-CN">Long Chengjiao 的命令行降噪器首版把电源嗡声压低了 20.9 dB，却让语音更难听清。作者发现，连原本干净的录音经过处理也会受损。给播客、访谈或转录流程换降噪器时，可以把一段干净录音也纳入每次回归测试。</p>

<p lang="en">The first version of Long Chengjiao’s command-line denoiser cut mains hum by 20.9 dB while making speech harder to understand. The author found that processing even damaged recordings that started out clean. If you change the denoiser in a podcast, interview, or transcription workflow, include a clean recording in every regression run.</p>

<p lang="zh-CN">保存干净原声，用它制作带噪副本，再用同一套设置分别处理带噪副本和干净副本。用原声作参考，分别计算带噪输入和降噪输出的 STOI（短时客观可懂度），以输出分数减去输入分数。干净副本也走一遍相同的处理流程，单独记录分数变化，试听有没有丢掉较轻的辅音或词尾。</p>

<p lang="en">Keep the clean original and use it to make a noisy copy. Run the noisy copy and a clean copy through the same denoiser settings. Use the original as the reference for both the noisy input and the denoised output when computing STOI (Short-Time Objective Intelligibility), then subtract the input score from the output score. Record the change for the clean copy separately and listen for quiet consonants or word endings that may have disappeared.</p>

<p lang="zh-CN">汇总时同时保留平均变化和最差样本。Long Chengjiao 用四段真实人声和六种噪声条件组成 24 个测试组合，以默认设置处理。作者报告，改版的平均 STOI 增加 0.0113，最差一组仍下降 0.0022。这些数值来自作者的小样本测试，适合用来理解为什么要保留逐条结果。<a href="https://dev.to/gem3match/i-measured-my-denoiser-with-stoi-instead-of-db-and-the-first-version-was-making-audio-worse-4np6">作者的测试记录</a></p>

<p lang="en">Keep the worst case alongside the average when you summarize a run. Long Chengjiao tested four real voice recordings across six noise conditions for 24 combinations, using the denoiser’s default settings. The revised version gained 0.0113 STOI on average, while the worst case fell by 0.0022. Those figures come from the author’s small test set and show why it helps to keep the results for each clip. <a href="https://dev.to/gem3match/i-measured-my-denoiser-with-stoi-instead-of-db-and-the-first-version-was-making-audio-worse-4np6">Author’s test report</a></p>
