---
category: "open-source"
summaryEn: "A small open-source project documents a way to return background job results to a Codex conversation, with local logs and a CLI capability requirement for automatic wake-up."
summaryZh: "这个开源项目提出将后台任务结果送回 Codex 对话，并保留本地日志；自动唤醒取决于 CLI 是否支持相应能力。"
tags: ["codex", "open-source", "developer-tools", "agents"]
titleEn: "codex-async tries to bring Codex back when a long job finishes"
titleZh: "长任务结束后，codex-async 尝试唤醒原来的 Codex 对话"
type: "open-source"
version: "Repository documentation verified 2026-12-20"
verified: "2026-12-21"
status: "current"
tested: false
project: "b55fdf8e1afe592e119e673156363cc1bd05d6c9089483fd032aeb2f97920f89"
editorial: {"score": 72, "tier": "standard", "audience": "core"}
published: "2026-12-21T08:13:49+08:00"
sources: [{"title": "Solost475/codex-async", "url": "https://github.com/Solost475/codex-async"}]
---
<p lang="zh-CN">构建或测试需要等很久时，<a href="https://github.com/Solost475/codex-async">codex-async</a> 的项目文档提出了一种交接方式：让任务在后台运行，结束后尝试把结果送回原来的 Codex 对话。项目于 2026 年 12 月公开，其 README 称完整日志保存在本地，对话中显示退出码、耗时、摘要和日志路径；多个任务可以并行，全部结束后只唤醒一次。</p>

<p lang="en">For a long build or test, <a href="https://github.com/Solost475/codex-async">codex-async</a> proposes a handoff: run the work in the background and attempt to return the result to the original Codex conversation when it finishes. Published in December 2026, the project says in its README that full logs stay local while the conversation receives an exit code, elapsed time, summary and log path. Multiple tasks can run in parallel, with one wake-up after they all finish.</p>

<p lang="zh-CN">项目面向 Codex CLI 和 Desktop 用户，需要 Git、Python 3.10 及以上版本和已登录的 Codex CLI。自动唤醒还要求 CLI 支持 <code>codex app-server proxy</code> 或 <code>codex queue --resume</code>。默认安装会向用户级 Codex 指令文件追加一段可移除的交接偏好；只想安装工具和技能的用户可选择 <code>--no-guidance</code>。这些能力和条件来自项目文档，本文未进行运行测试。</p>

<p lang="en">The project targets Codex CLI and Desktop users and requires Git, Python 3.10 or later, and a signed-in Codex CLI. Automatic wake-up additionally requires CLI support for <code>codex app-server proxy</code> or <code>codex queue --resume</code>. By default, installation appends removable handoff guidance to the user-level Codex instructions; users who only want the tool and skill can choose <code>--no-guidance</code>. These capabilities and requirements come from the project documentation; we did not run the tool.</p>
