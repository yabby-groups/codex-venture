---
category: "agents"
summaryEn: "Shadowbrake describes a way to hold back agent writes while returning simulated results so a multi-step run can continue."
summaryZh: "Shadowbrake 用模拟返回值让被拦截写操作后的步骤继续执行，帮助开发者观察 Agent 的完整流程。"
tags: ["agents", "shadow-mode", "python"]
titleEn: "Shadowbrake lets an agent continue after a blocked write"
titleZh: "拦下真实写入后，Shadowbrake 让 Agent 继续走完流程"
type: "open-source"
version: "README verified 2026-12-30"
verified: "2026-12-30"
status: "current"
tested: false
project: "77948cd6b067ed35433a6e7d80162a4c09f70023aae84703fbdfa883b9487ad7"
editorial: {"score": 75, "tier": "standard", "audience": "core"}
published: "2026-12-30T20:00:38+08:00"
sources: [{"title": "braggsystems/shadowbrake", "url": "https://github.com/braggsystems/shadowbrake"}]
---
<p lang="zh-CN">想观察一个多步骤 Agent 接下来会做什么，又不想让它真的写入数据，可以给被拦截的操作提供模拟返回值。Bragg Systems 的 <a href="https://github.com/braggsystems/shadowbrake">Shadowbrake</a> 把这个思路称为影子运行：读取操作可以通过，写入操作可以被拦截，Agent 则凭返回值继续后续步骤。</p>

<p lang="en">To observe what a multi-step agent does next without letting it write real data, a developer can give an intercepted operation a simulated return value. Bragg Systems calls this shadow mode in <a href="https://github.com/braggsystems/shadowbrake">Shadowbrake</a>: reads can pass through, writes can be held back, and the agent can continue using the supplied result.</p>

<p lang="zh-CN">项目 README 说明，<code>shadow_result</code> 可以是每次调用时深拷贝的静态值，也可以由接收原工具调用参数的函数生成。这样设计是为了在试运行期间观察更完整的执行轨迹；后续行为仍取决于模拟结果是否符合实际情况。文档还描述了确定性策略、审计记录和全局停止开关，但没有提供生产环境效果的证据。Shadowbrake 是采用 MIT 许可证的 Python 项目；本文依据文档，未运行测试。</p>

<p lang="en">The README says <code>shadow_result</code> can be a static value deep-copied for each call, or a function that receives the original tool arguments. The design is intended to expose more of the agent's trajectory during a trial run; what follows still depends on how well the simulated result represents reality. The documentation also describes deterministic policies, audit logging and a global kill switch, but provides no evidence of production outcomes. Shadowbrake is an MIT-licensed Python project; this account is based on its documentation and was not tested.</p>
