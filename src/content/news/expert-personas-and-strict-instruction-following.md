---
category: "models"
summaryEn: "In a paired study of eight models, persona prompts deepened expert content while strict instruction-following accuracy fell by 17 to 30 percentage points."
summaryZh: "一项覆盖八个模型的配对研究发现，角色提示让专业内容更深入，严格指令遵循准确率同时下降了 17 至 30 个百分点。"
tags: ["prompting", "evaluation", "instruction-following"]
titleEn: "Expert personas deepened answers and made models miss more hard requirements"
titleZh: "加上专家人设，答案更深入，模型也更容易漏掉硬要求"
editorial: {"score": 87, "tier": "featured", "audience": "core"}
published: "2026-11-29T04:31:44+08:00"
sources: [{"title": "How Persona Conditioning Changes Open-Ended Task Execution: A Paired Evaluation of Behavioral Gains and Reliability Costs", "url": "https://arxiv.org/abs/2611.31264"}]
---
<p lang="zh-CN">给模型加上专家角色，可能让答案更有深度，也更容易漏掉硬要求。arXiv 预印本 2611.31264 v1 的作者对八个模型做了配对评估。加入角色设定后，专业内容更深入，流程执行也更贴合任务。控制回答长度后，这两项收益依然存在。与此同时，八个模型的严格指令遵循准确率都下降了，降幅为 17 至 30 个百分点。作者还观察到，模型更容易补入缺乏依据的现实细节。</p>

<p lang="en">Giving a model an expert persona can deepen its answers while making it more likely to miss hard requirements. In arXiv preprint 2611.31264 v1, the authors ran a paired evaluation across eight models. Persona prompts improved the depth of expert content and adherence to task procedures, even after controlling for answer length. At the same time, strict instruction-following accuracy fell by 17 to 30 percentage points across all eight models. The authors also observed more unsupported real-world details.</p>

<p lang="zh-CN">研究使用从真实角色扮演日志扩展出的模拟多轮对话，对照两边使用相同的任务内容和约束。要判断团队模板里那句「你是一位资深专家」值不值得留，可以用同一批任务各跑一遍有角色和无角色的版本，分别检查专业细节是否更到位、交付硬要求是否满足，以及新增事实有没有依据。论文的降幅来自特定评估，团队模板可以用自己的任务重新测量。</p>

<p lang="en">The study used simulated multi-turn conversations extended from real role-play logs, with the same task content and constraints in both conditions. To decide whether to keep “You are a seasoned expert” in a team template, run the same tasks with and without the persona. Check separately whether the answers offer better domain detail, meet every hard delivery requirement, and support any factual claims they add. The reported drop comes from this study’s evaluation, so measure it on the tasks your own template handles.</p>
