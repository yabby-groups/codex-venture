---
category: "models"
summaryEn: "Astra used the way a bumper component folded in simulation to guide each redesign. OpenAI reports nearly twice the energy absorption of the rectangular starting shape at the same peak force."
summaryZh: "Astra 根据保险杠后方吸能盒在仿真中的折叠方式选择下一处修改。OpenAI 披露，最终方案在传递相同峰值力的情况下，吸能接近矩形初件的两倍。"
tags: ["astra", "mazda", "simulation", "codex-skills"]
titleEn: "How Astra used crash simulations to decide where to reshape a Mazda part"
titleZh: "看零件怎么折，再决定改哪里：Astra 的马自达碰撞仿真案例"
editorial: {"score": 80, "tier": "standard", "audience": "core"}
published: "2026-12-10T18:00:32+08:00"
sources: [{"title": "How Mazda and OpenAI are rethinking automotive design with Astra", "url": "https://openai.com/index/mazda-openai-automotive-design-astra"}]
---
<p lang="zh-CN">在马自达与 OpenAI 的案例里，Astra 每跑完一轮碰撞仿真，就根据保险杠后方的吸能盒是怎么折叠的，决定下一轮改哪里。OpenAI 在 2026 年 12 月 9 日披露，经过数十轮迭代，得到的方案比起始的矩形件更轻，在仿真中吸收的能量接近两倍，向车身其余部分传递的峰值力相同。</p>

<p lang="en">After each crash simulation in a Mazda and OpenAI case study, Astra examined how the crash can behind the bumper folded and used that information to decide where to reshape it. OpenAI reported on December 9, 2026, that after dozens of iterations, the resulting design was lighter than the starting rectangular blank and absorbed nearly twice as much energy in simulation while transmitting the same peak force to the rest of the vehicle.</p>

<p lang="zh-CN">团队把马自达的设计和仿真规范写进 Codex Skills，给 Astra 设定了吸能目标和峰值力上限。Astra 用 Siemens NX 修改形状，再用 HyperMesh 把模型划分成仿真所需的小单元。每轮除了测出吸能和峰值力，还能看到零件在哪里折、怎么折。对习惯让 Agent 写代码再跑测试的开发者来说，这个案例给出了一个可迁移的判断标准：每轮输出里有没有能指向下一处修改的细节？这里的性能比较限于仿真中的方案和矩形初件。</p>

<p lang="en">The team put Mazda’s design and simulation guidelines into Codex Skills and gave Astra an objective: maximize energy absorption within a peak-force limit. Astra reshaped the part in Siemens NX and used HyperMesh to split the model into small elements for simulation. Each run produced energy and force measurements as well as a view of where and how the part folded. If you already have an agent write code and run tests, the question carries over. Does each run tell the agent where to make its next edit? The reported performance comparison covers the simulated design and its rectangular starting point. <a href="https://openai.com/index/mazda-openai-automotive-design-astra">OpenAI’s case study</a></p>
