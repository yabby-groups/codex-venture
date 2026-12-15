---
category: "coding"
summaryEn: "Meta describes an experimental pipeline that makes privacy requirements testable and uses AI to check code, with engineers and domain experts involved in the judgment."
summaryZh: "Meta 描述了一项实验：把隐私要求具体化后，用 AI 协助检查代码，并由工程师和领域专家参与判断。"
tags: ["privacy", "code-review", "ai"]
titleEn: "Meta Tests AI Checks Against Privacy Requirements"
titleZh: "Meta 试用 AI 检查代码，先把隐私要求变成可测试的问题"
editorial: {"score": 57, "tier": "standard", "audience": "core"}
published: "2026-12-15T18:00:18+08:00"
sources: [{"title": "Exploring AI-Assisted Privacy Vulnerability Discovery", "url": "https://engineering.fb.com/2026/12/14/security/exploring-ai-assisted-privacy-vulnerability-discovery"}]
---
<p lang="zh-CN">用户用于双重身份验证的电话号码如果泄露到另一个系统，就可能出现隐私要求与实际实现不一致的问题。Meta 正在试验一条检查流程：先把隐私要求具体化到足以测试，再让 AI 协助对照代码检查实现。对开发者来说，这提供了一个检查思路：把「保护电话号码」这类要求落实到数据可以流向哪里等可核对的问题上。</p>

<p lang="en">A phone number used for two-factor authentication leaking into another system is one example of an implementation falling short of a privacy requirement. Meta is experimenting with a pipeline that makes privacy requirements specific enough to test, then uses AI to help check code against them. For developers, the approach suggests turning a requirement such as protecting a phone number into checkable questions about where that data can flow.</p>

<p lang="zh-CN">Meta 的 Collin Greene 和 Zach Miller 在<a href="https://engineering.fb.com/2026/12/14/security/exploring-ai-assisted-privacy-vulnerability-discovery">文章</a>中表示，这项工作仍处于实验阶段，工程师和领域专家的判断仍参与其中。作者称文章还分享了构建类似流程的示例提示词；这种检查是现有保护措施的补充，不能保证发现所有隐私问题。</p>

<p lang="en">In their <a href="https://engineering.fb.com/2026/12/14/security/exploring-ai-assisted-privacy-vulnerability-discovery">article</a>, Meta’s Collin Greene and Zach Miller describe the work as experimental and say engineers and subject matter experts remain involved in judgment. The authors say the article also shares sample prompts for building a similar pipeline. The check supplements existing safeguards and cannot be expected to catch every privacy issue.</p>
