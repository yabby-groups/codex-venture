---
category: "video"
summaryEn: "A reported five-second portrait animation tightened its framing despite a locked-camera prompt. Review the outfit and background edits before checking the video’s expression and composition."
summaryZh: "一次五秒人物动画在“锁定镜头”指令下仍出现取景收紧。先验收换装和背景图，再检查视频中的表情与构图，可以更早发现错误。"
tags: ["ai-video", "portrait-animation", "workflow"]
titleEn: "Check the intermediate images before animating a portrait"
titleZh: "人物头像做成动画前，先检查每一张中间图"
type: "workflows"
version: "Pixmint 作者于 2026-12-18 记录的 Wan 3.0 480p 人物动画案例"
verified: "2026-12-18"
status: "current"
tested: false
editorial: {"score": 73, "tier": "standard", "audience": "core"}
published: "2026-12-18T16:00:35+08:00"
sources: [{"title": "Comparing 11 AI Video Models in 2026: HappyWan 45s vs Seedance 2.5 vs MiniMax H3 2K", "url": "https://dev.to/xuchuan_yang_0aea3675e70e/comparing-11-ai-video-models-in-2026-happywan-45s-vs-seedance-25-vs-minimax-h3-2k-15im"}]
---
<p lang="zh-CN">“锁定镜头”的指令没有让五秒人物动画保持原样：Pixmint 的 xuchuan yang 报告说，成片里的笑容逐渐闭合，人物在画面中所占的空间也变大了。这个例子提示创作者，验收人物动画时不仅要看脸是否相似，还要检查表情和取景是否符合要求。</p>

<p lang="en">A “locked camera” instruction did not keep a five-second portrait animation unchanged. Pixmint’s xuchuan yang reports that the subject’s smile closed and the framing tightened. The example is a reminder to check expression and composition alongside facial similarity when reviewing an animated portrait.</p>

<h2><span lang="zh-CN">在每一步停下来检查</span><span lang="en">Review each intermediate image</span></h2>

<p lang="zh-CN">作者先用 Nano Banana 2 给街拍人物换上海军蓝西装，再用 GPT Image 2.6 Sunburst 把背景换成明亮办公室，最后将办公室图片作为 Wan 3.0 的首帧参考，以 480p 设置生成动画。每一步都留下了可单独验收的图片：换装后检查脸和服饰，换背景后再检查领带等细节以及人物构图。若办公室图里的领带已经变错，重新生成动作不会修复传给视频模型的那张参考图。</p>

<p lang="en">The author used Nano Banana 2 to put the subject of a street portrait in a navy suit, then GPT Image 2.6 Sunburst to move him into a bright office. The office image became the first-frame reference for a Wan 3.0 animation at 480p. Each intermediate image offers a review point: check the face and clothing after the outfit edit, then check details such as the tie and the framing after the background edit. If the tie is already wrong in the office image, rerunning the motion request will still pass the flawed reference to the video model.</p>

<p lang="zh-CN">视频生成后，对照首帧和末帧检查笑容、脸、衣服与人物在画面中的位置；有条件时也看中间帧。作者报告的三帧 dlib 人脸距离相对原始街拍从 0.196 增至 0.220，但这只是该次运行的测量，不能单凭它判断视觉质量或推断其他模型的表现。作者也说明，没有 11 个模型的匹配生成结果可用于质量排名。</p>

<p lang="en">After generating the video, compare its first and last frames for the smile, face, clothing and the subject’s position; inspect a middle frame too when possible. The author reports that the dlib face distance from the original street portrait rose from 0.196 to 0.220 across three sampled frames. That measurement describes this run alone; it does not establish visual quality or predict how other models will perform. The author also says there was no matched set of renders from all 11 models for a quality ranking.</p>
