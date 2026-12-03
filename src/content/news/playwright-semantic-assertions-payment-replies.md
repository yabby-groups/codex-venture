---
category: "coding"
summaryEn: "An alpha Playwright library uses a local Ollama model to judge meaning. For payment replies, pair that judgment with exact checks for amount and currency."
summaryZh: "一个 alpha 阶段的 Playwright 库用本地 Ollama 模型判断回复含义。测支付回复时，可以把支付状态交给语义断言，金额和币种单独精确校验。"
tags: ["playwright", "ollama", "testing", "semantic-assertions"]
titleEn: "Testing chatbot payment replies when the wording can change"
titleZh: "客服机器人换个说法可以通过测试，金额错了怎么拦？"
type: "open-source"
version: "Alpha, README documentation as of 2026-12-02"
verified: "2026-12-03"
status: "current"
tested: false
project: "e774e70432e780936d212e89702725ca817950bdecea91f30555a929b0aa0441"
editorial: {"score": 79, "tier": "standard", "audience": "core"}
published: "2026-12-03T08:10:43+08:00"
sources: [{"title": "abhi41289/playwright-ai-assertions", "url": "https://github.com/abhi41289/playwright-ai-assertions"}]
---
<p lang="zh-CN">客服机器人把「已成功支付 ₹500」改成「₹500 的付款已完成」，Playwright 的逐字匹配可能失败。可如果机器人把 ₹500 写成 ₹50，测试就应该报错。Abhishek Raj P 的 <code>playwright-ai-assertions</code> 在 2026 年 12 月 2 日的仓库资料中给出了支付回复的例子。这个库把语义断言接进 Playwright 的 <code>expect()</code>，默认由本地 Ollama 模型判断回复是否传达了预期含义。</p>

<p lang="en">A chatbot can turn “Your payment of ₹500 was successful” into “We received your ₹500 payment” and break a Playwright test that expects the exact wording. If the bot changes ₹500 to ₹50, the test should fail. Abhishek Raj P’s <code>playwright-ai-assertions</code> uses a payment reply to illustrate the wording problem in the repository documentation reviewed on December 2, 2026. The library adds semantic assertions to Playwright’s <code>expect()</code> and defaults to a local Ollama model to judge whether a reply conveys the expected meaning.</p>

<p lang="zh-CN">给支付回复写测试时，可以让语义断言检查用户能否读出「支付成功」，再从同一条回复中提取支付金额和币种，与测试预设的值分别做精确比较。这样，措辞变化可以通过，而金额写成 50 会在金额检查处报错。README 将项目标为 alpha。目前尚未实测这个 matcher 对错误金额的判断，也没有重复运行的数据可用来评估稳定性。<a href="https://github.com/abhi41289/playwright-ai-assertions">项目 README</a></p>

<p lang="en">For a payment reply, use a semantic assertion to check whether the message communicates success. Then extract the amount and currency from the same reply and compare each with the expected value. The wording can vary, and a reply that says 50 fails the amount check. The README marks the project as alpha. This article draws on the documentation, so how the matcher itself handles the wrong amount and how consistently it judges repeat runs remain unverified. <a href="https://github.com/abhi41289/playwright-ai-assertions">Project README</a></p>
