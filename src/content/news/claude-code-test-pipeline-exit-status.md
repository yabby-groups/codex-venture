---
category: "coding"
summaryEn: "Run a deliberately failing Node.js test through the same log-trimming pipeline twice to see whether the failure reaches the next step."
summaryZh: "用一个故意失败的 Node.js 测试，对照开启 pipefail 前后的退出状态，确认裁剪日志后下一步仍能收到失败信号。"
tags: ["claude-code", "bash", "zsh", "node-js"]
titleEn: "When Claude Code reports success after a failed test"
titleZh: "测试明明失败，Claude Code 为什么显示成功？"
blocks: [{"code": "(set +o pipefail; node --test pipeline.test.cjs 2>&1 | tail -n 5)\nprintf 'Without pipefail: %s\\n' \"$?\"\n\n(set -o pipefail; node --test pipeline.test.cjs 2>&1 | tail -n 5)\nprintf 'With pipefail: %s\\n' \"$?\"", "file": "", "kind": "code", "language": "bash", "title": {"en": "Check both pipeline statuses in an interactive shell", "zh": "在交互式终端里对照两次管道的退出状态"}}]
type: "tutorials"
version: "Bash and Zsh pipelines with Node.js built-in test runner"
verified: "2026-12-12"
status: "current"
tested: false
editorial: {"score": 88, "tier": "featured", "audience": "core"}
published: "2026-12-12T00:00:19+08:00"
sources: [{"title": "Claude Code Pipes npm test to tail: 75 Failed Checks Exited 0", "url": "https://dev.to/ji_ai/claude-code-pipes-npm-test-to-tail-75-failed-checks-exited-0-3198"}]
---
<p lang="zh-CN">Claude Code 跑完一条带 <code>tail</code> 的测试命令，工具显示成功时，退出码 0 可能来自 <code>tail</code>。Bash 和 Zsh 默认把最后一条命令的退出状态当作整个管道的状态。只要 <code>tail</code> 正常读完，上游测试即使失败，管道也可以返回 0。后面接着的 <code>&amp;&amp;</code> 会按这个状态决定是否继续。</p>

<p lang="en">When Claude Code reports success for a test command piped into <code>tail</code>, the zero exit status may belong to <code>tail</code>. Bash and Zsh default to using the last command’s status for the whole pipeline. If <code>tail</code> finishes normally, the pipeline can return zero even when the test runner fails. A command chained with <code>&amp;&amp;</code> uses that pipeline status to decide whether to run.</p>

<p lang="zh-CN">用支持 <code>node --test</code> 的 Node.js 做一次对照。在空目录建一个 <code>pipeline.test.cjs</code>，写入 <code>require('node:test')('deliberate failure', () =&gt; require('node:assert/strict').equal(1, 2))</code>。先单独跑 <code>node --test pipeline.test.cjs</code>，确认输出里有断言失败。再到普通交互式 Bash 或 Zsh 终端运行下面的命令。预期第一次打印 0，第二次打印非零状态。两次都只显示最后五行，每次的 <code>printf</code> 都紧跟在管道所在的子 Shell 之后，读取刚结束的状态。</p>

<p lang="en">To check the behavior, use a Node.js version that supports <code>node --test</code>. In an empty directory, create <code>pipeline.test.cjs</code> containing <code>require('node:test')('deliberate failure', () =&gt; require('node:assert/strict').equal(1, 2))</code>. Run <code>node --test pipeline.test.cjs</code> on its own and confirm the output shows an assertion failure. Then run the block below in a regular interactive Bash or Zsh session. Expect zero the first time and a nonzero status the second time. Both runs show only the last five lines, and each <code>printf</code> immediately reads the status of the subshell that ran the pipeline.</p>

<p lang="zh-CN">检查项目里的测试、构建和 lint 命令时，先看哪些命令会把输出交给 <code>tail</code> 或 <code>tee</code>，再看管道的状态会不会放行下一步。需要裁剪输出时，在执行该管道的同一个 Shell 里开启 <code>pipefail</code>，并用一次已知失败确认后续步骤会停住。jidonglab 的原文来自作者本机近 30 天的会话回查。457 条未保护的检查管道里，有 75 条同时出现失败标记和成功状态。这个数字的范围仅限那批会话。<a href="https://dev.to/ji_ai/claude-code-pipes-npm-test-to-tail-75-failed-checks-exited-0-3198">jidonglab 的原文</a></p>

<p lang="en">When reviewing test, build, and lint commands, look for output piped into <code>tail</code> or <code>tee</code>, then check whether the pipeline status gates a subsequent step. If you need to trim the output, enable <code>pipefail</code> in the same shell that runs the pipeline and use a known failure to confirm the next step stops. In a review of local sessions from the preceding 30 days, jidonglab found failure markers alongside successful statuses in 75 of 457 unprotected check pipelines. The count covers that author’s sessions. <a href="https://dev.to/ji_ai/claude-code-pipes-npm-test-to-tail-75-failed-checks-exited-0-3198">jidonglab’s write-up</a></p>
