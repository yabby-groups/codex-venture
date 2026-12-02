---
category: "coding"
summaryEn: "A handful of labeled photos can show whether your extraction keeps prices with the right dishes and leaves unreadable fields empty."
summaryZh: "用几张标注过的难图检查两件事：价格有没有配到正确的菜，模糊到看不清的字段有没有留空。"
tags: ["vision-models", "structured-output", "pydantic", "evaluation"]
titleEn: "The menu JSON is valid. Did the price land on the right dish?"
titleZh: "菜单 JSON 校验通过了，菜价配对了吗？"
type: "workflows"
version: "Vision extraction and Pydantic validation workflow based on the December 1, 2026 source"
verified: "2026-12-02"
status: "current"
tested: false
editorial: {"score": 81, "tier": "standard", "audience": "core"}
published: "2026-12-02T20:03:00+08:00"
sources: [{"title": "Turning a Restaurant Menu Photo into Structured JSON with a Vision Model: Schema, Prompt and the Pitfalls", "url": "https://dev.to/raylei/turning-a-restaurant-menu-photo-into-structured-json-with-a-vision-model-schema-prompt-and-the-1lgg"}]
---
<p lang="zh-CN">双栏菜单里，左边的面条卖 28 元，右边的套餐卖 48 元。视觉模型即使把 48 元填给面条，也能交付一份通过类型校验的 JSON。验收时，把菜名、原文和同一道菜的价格当作一组来核对。</p>

<p lang="en">On a two-column menu, noodles on the left might cost 28 and a set meal on the right might cost 48. A vision model can assign 48 to the noodles and still return JSON that passes type validation. Review each dish name, its original spelling, and its price as a single record.</p>

<p lang="zh-CN">Ray Lei 建议先纠正照片方向、调整图片尺寸，再让视觉模型按分区和菜品直接输出，并用 Pydantic 校验结构。实际配置时，可以要求每道菜带上名称、可见原文和价格，允许看不清的价格返回 <code>null</code>。提示里明确要求只抄可见内容，并按版面确认价格归属。Pydantic 可以检查价格字段是否符合规定类型，菜价配对则需要对照照片验收。</p>

<p lang="en">Ray Lei recommends correcting orientation and adjusting image size before asking a vision model to return sections and dishes, then validating the structure with Pydantic. One way to set this up is to require a name, visible original text, and price for each dish, while allowing <code>null</code> for an unreadable price. Ask the model to copy visible content and use the layout to match prices to dishes. Pydantic can enforce the price field's type. Checking the pairing requires the photo.</p>

<p lang="zh-CN">挑几张双栏、斜拍和价格模糊的照片。提取前手工标出每道菜在哪一栏、价格归哪一道、哪些字段应该留空。逐条对照输出，分别记录错配、漏菜和看不清却被填上的价格。如果双栏照片反复出现错配，就先把这类图送人工复核。调整图片预处理或提示后，用同一组图复查。</p>

<p lang="en">Pick a few two-column, angled, and blurry menu photos. Before extraction, label each dish's column, which price belongs to it, and which fields should be empty. Compare the output row by row and record mismatched prices, omitted dishes, and prices filled in despite being unreadable. If two-column photos repeatedly produce mismatches, route those photos to manual review. Rerun the same set after changing image preprocessing or the prompt.</p>
