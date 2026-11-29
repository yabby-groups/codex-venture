---
category: "video"
summaryEn: "SceneTether uses the source image to anchor low-motion regions during generation. In tests on one video generator, post-generation compositing matched its static fidelity but left nearly twice the color drift in moving regions."
summaryZh: "SceneTether 在生成过程中用原图稳住低活动区域。在一个视频生成器的测试中，事后合成也能达到相近的静态保真度，运动区色漂却接近两倍。"
tags: ["scenetether", "image-to-video", "temporal-consistency"]
titleEn: "SceneTether limits color drift that a static background fix can leave behind"
titleZh: "长视频背景稳住了，水面还在变色？SceneTether 在生成时处理漂移"
editorial: {"score": 79, "tier": "standard", "audience": "core"}
published: "2026-11-29T19:45:36+08:00"
sources: [{"title": "SceneTether: Activity-Gated Value Anchoring for Long-Horizon Autoregressive Image Animation", "url": "https://arxiv.org/abs/2611.28134"}]
---
<p lang="zh-CN">让照片里的水流或烟雾持续运动时，生成器会参考最近的画面，背景里已经出现的偏差也会随之传下去。SceneTether 的作者用早期生成的潜表示估计哪些区域活动较少，随后固定这张活动图。生成器读取最新一帧的潜表示时，低活动区域的注意力值会与原图对应位置的值混合，高活动区域则继续使用近期生成的值。这项改动无需额外训练或增加去噪次数。</p>

<p lang="en">To keep water or smoke moving in an animated photo, a generator looks back at recent frames, carrying forward any background errors those frames already contain. The SceneTether authors estimate which regions move less from the first generated latents, then freeze that activity map. When the generator reads the newest latent, attention values in low-activity regions are blended with values from the corresponding locations in the source image. High-activity regions keep their recent generated values. The change requires no extra training or denoising passes.</p>

<p lang="zh-CN">作者在 Causal Forcing++ 上测试时发现，用同一张活动图在生成后做像素合成，静态区域的保真度与 SceneTether 相当，运动区域的色漂却接近后者的两倍。论文中的四分钟对比来自预先选定的子集。验收自己的长镜头时，可以把背景保真和运动区域的颜色稳定性分开检查，比如分别看岸边是否走样、水面是否逐渐变色。</p>

<p lang="en">In the authors’ tests on Causal Forcing++, compositing pixels after generation with the same activity map matched SceneTether’s static-region fidelity, yet left nearly twice as much color drift in moving regions. The paper’s four-minute comparison used a preselected subset. When reviewing a long shot, check background fidelity and color stability in moving regions separately. A shoreline can hold its shape while the water gradually changes color.</p>
