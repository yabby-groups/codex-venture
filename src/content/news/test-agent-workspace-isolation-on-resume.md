---
category: "agents"
summaryEn: "Mai Chi Bao's per-conversation Docker design suggests a two-part regression test. Write different drafts to the same relative path in parallel, then resume one thread and check which draft it reads."
summaryZh: "从 Mai Chi Bao 的一会话一容器设计提炼一个回归用例。先让两条线程并发写入同名文件，再恢复其中一条，核对它读到的是哪份草稿。"
tags: ["ai-agents", "docker", "checkpoints", "regression-testing"]
titleEn: "Two agent conversations, one filename. Which draft comes back on resume?"
titleZh: "两条 Agent 会话写了同名草稿，恢复时会读到哪一份？"
type: "workflows"
version: "Content Studio sandbox design, 2026-12-09"
verified: "2026-12-10"
status: "current"
tested: false
editorial: {"score": 84, "tier": "standard", "audience": "core"}
published: "2026-12-10T16:06:06+08:00"
sources: [{"title": "📦 One Sandbox Per Conversation: Giving Every AI Agent Its Own Docker Container", "url": "https://dev.to/mrzaizai2k/one-sandbox-per-conversation-giving-every-ai-agent-its-own-docker-container-9d9"}]
---
<p lang="zh-CN">两条 Agent 对话都把草稿写到 <code>blogs/post.md</code>。如果它们共用工作目录，晚写入的草稿就可能覆盖前一份。Mai Chi Bao 用一篇 Rust 稿和一篇河粉稿说明这个问题。在他的 Content Studio 设计里，每条会话线程绑定一个 Runner（负责执行该会话任务的组件）和一个 Docker 容器。模型与检查点后端共享，每条线程则有自己的工作目录，并在其中放入 <code>AGENTS.md</code> 和 <code>skills/</code>。</p>

<p lang="en">Two agent conversations both save a draft to <code>blogs/post.md</code>. If they share a working directory, the later write can overwrite the earlier one. Mai Chi Bao illustrates the problem with one draft about Rust and another about pho. In Bao's Content Studio design, each conversation thread has its own runner, which executes the thread's tasks, and its own Docker container. The model and checkpoint backend are shared. Each thread has a separate workspace with its own copies of <code>AGENTS.md</code> and <code>skills/</code>.</p>

<p lang="zh-CN">可以把这个例子变成并发回归用例。启动两条线程，让它们同时把不同的固定文字写到同一个相对路径 <code>blogs/post.md</code>。写完后，从各自线程读回文件，逐一核对内容。再暂停其中一条并从检查点恢复，让它读同一路径。恢复后的会话应当读到自己原先写下的文字。首次读回检验工作区有没有串线，恢复后读回检验检查点能否把线程带回正确的工作区。</p>

<p lang="en">Turn the example into a concurrency regression test. Start two threads and have them write distinct fixed strings to the same relative path, <code>blogs/post.md</code>, concurrently. Read the file back from each thread and compare it with what that thread wrote. Then stop one thread, resume it from a checkpoint, and read the same path again. The resumed thread should see its own original string. The first readback checks workspace separation, and the second checks that resuming a thread reconnects it to the right workspace.</p>

<p lang="zh-CN">共享检查点后端时，可以在线程记录里明确关联检查点和工作区，方便排查恢复时拿错目录的问题。这项回归检查只覆盖同名文件和恢复路径。Bao 另外指出，挂载 <code>docker.sock</code> 会带来严重的安全风险。这个套接字是发出 Docker 控制请求的入口，文件没有串线也无法说明该入口的权限是否受限。<a href="https://dev.to/mrzaizai2k/one-sandbox-per-conversation-giving-every-ai-agent-its-own-docker-container-9d9">Mai Chi Bao 的 Content Studio 设计记录</a></p>

<p lang="en">With a shared checkpoint backend, record the checkpoint and workspace association for each thread so a wrong-directory resume is easier to trace. This regression check covers filename collisions and workspace selection on resume. Bao also flags the security risk of mounting <code>docker.sock</code>, the interface for sending control requests to Docker. A clean file readback tells you little about which requests that socket permits. <a href="https://dev.to/mrzaizai2k/one-sandbox-per-conversation-giving-every-ai-agent-its-own-docker-container-9d9">Mai Chi Bao's Content Studio design notes</a></p>
