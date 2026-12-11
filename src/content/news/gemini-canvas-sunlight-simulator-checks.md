---
category: "coding"
summaryEn: "ORIOTI traced an all-zero sunlight reading to a reversed condition. Two cases with predictable answers give you a starting point for checking your own generated calculator."
summaryZh: "ORIOTI 把始终为零的日照读数追到了一个写反的条件。用两个结果明确的场景，也能检查自己生成的计算器。"
tags: ["gemini-canvas", "prototyping", "validation"]
titleEn: "Gemini Canvas built a sunlight simulator that always read zero"
titleZh: "Gemini Canvas 做出了会动的楼影，日照却总是零分钟"
type: "workflows"
version: "ORIOTI’s Gemini Canvas prototype, December 2026"
verified: "2026-12-12"
status: "current"
tested: false
editorial: {"score": 85, "tier": "featured", "audience": "core"}
published: "2026-12-12T00:00:19+08:00"
sources: [{"title": "Building a 3D Apartment Sunlight Simulator in Gemini Canvas", "url": "https://dev.to/orioti/building-a-3d-apartment-sunlight-simulator-in-gemini-canvas-46ei"}]
---
<p lang="zh-CN">拖动日期滑块，三栋公寓楼的阴影跟着移动，五楼窗户的日照读数却始终是零。ORIOTI 用 Gemini Canvas 做首尔公寓日照原型时，第一版就出现了这个问题。作者查看代码后发现，判断阳光是否照到窗户的条件写反了。作者用自然语言指出问题，Gemini 修改判断后，原型开始给出作者认为合理的读数。<a href="https://dev.to/orioti/building-a-3d-apartment-sunlight-simulator-in-gemini-canvas-46ei">ORIOTI 的制作记录</a></p>

<p lang="en">As the date slider moved, so did the shadows cast by the three apartment buildings. The fifth-floor window still showed zero minutes of sunlight. That was the first version of ORIOTI’s Seoul apartment simulator in Gemini Canvas. In the generated code, the author found that the check for whether sunlight reached the window was reversed. After the author described the bug in plain language, Gemini changed the condition and the prototype started returning values the author found plausible. <a href="https://dev.to/orioti/building-a-3d-apartment-sunlight-simulator-in-gemini-canvas-46ei">ORIOTI’s build notes</a></p>

<p lang="zh-CN">验收自己的原型时，先给两个固定时刻写下预期。太阳在窗前且光路无遮挡时，这一刻应有直射光。太阳在地平线下时，这一刻应无直射光。用日期和时间控件切到这两个条件，检查瞬时状态。如果界面只显示全天累计分钟数，可以先让 Canvas 显示当前时刻的采光判定，避免拿某一刻的预期去核对全天总量。</p>

<p lang="en">To check your own prototype, write down the expected result at two fixed times. The window should receive direct sun when the sun is in front of it and the path is clear. It should receive none when the sun is below the horizon. Use the date and time controls to reach those conditions and check the state at each instant. If the interface only shows the daily total, ask Canvas to expose the current sunlit state so you can check each moment directly.</p>

<p lang="zh-CN">再只改一个会改变遮挡的参数，观察累计读数。ORIOTI 报告，在冬至场景里，前方是 15 层楼，观察点是中间楼的五楼南向窗。楼栋中心间距从 34 米增至 50 米时，原型的全天日照读数从 2 小时 50 分钟升到 5 小时 16 分钟。这两个数来自作者的原型。若要据此判断一套真实公寓的采光，还需要用现场观测或独立计算核对。</p>

<p lang="en">Then change one input that affects shading and watch the accumulated total. In ORIOTI’s winter-solstice scenario, a 15-story building stood in front of a south-facing window on the fifth floor of the middle building. Increasing the center-to-center spacing from 34 to 50 meters moved the prototype’s daily total from 2 hours 50 minutes to 5 hours 16 minutes. Those figures come from the author’s prototype. Using them to assess a real apartment would require checking against site observations or an independent calculation.</p>
