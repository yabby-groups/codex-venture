---
category: "coding"
summaryEn: "Use historical fixes to compare coding agents on two measures: how often they pass the tests and how often a reviewer would merge the patch as written."
summaryZh: "用仓库里的历史修复比较编程 Agent。固定模型和测试条件，再用盲审分别统计测试通过率和原样可合并率。"
tags: ["coding-agents", "evaluation", "code-review", "picocli"]
titleEn: "49 runs passed the tests. Only 26 patches were ready to merge."
titleZh: "49 次测试通过，只有 26 个补丁可直接合并"
type: "workflows"
version: "2026-11-30 picocli evaluation / Claude Code 2.1.312 / Claude Sonnet 5.5"
verified: "2026-12-01"
status: "current"
tested: false
editorial: {"score": 83, "tier": "standard", "audience": "core"}
published: "2026-12-01T20:00:32+08:00"
sources: [{"title": "Green tests, mergeable patches: Garuda and Claude Code on picocli", "url": "https://dev.to/madhusudhan_suv/green-tests-mergeable-patches-garuda-and-claude-code-on-picocli-1fmb"}]
---
<p lang="zh-CN">49 次通过测试的运行里，只有 26 个补丁获准原样合并。Madhusudhan V 用 Java 命令行库 picocli 的 10 个历史修复比较 Garuda 和 Claude Code，并在隐藏工具名称后审查通过测试的补丁。其余 23 个里，11 个改过才能合并，12 个被拒。<a href="https://dev.to/madhusudhan_suv/green-tests-mergeable-patches-garuda-and-claude-code-on-picocli-1fmb">原始实验记录</a></p>

<p lang="en">Of 49 runs that passed the tests, only 26 produced patches the reviewer would merge as written. Madhusudhan V compared Garuda and Claude Code on 10 historical fixes from picocli, a Java command-line library, then reviewed the passing patches with the tool names hidden. Of the remaining 23, 11 needed edits and 12 were rejected. <a href="https://dev.to/madhusudhan_suv/green-tests-mergeable-patches-garuda-and-claude-code-on-picocli-1fmb">Original evaluation report</a></p>

<p lang="zh-CN">用自己的仓库做一轮时，先挑能用测试验证的历史修复。确认同一组测试在修复前失败、修复后通过，再让每个工具从修复提交的父提交起步，只提供提交说明和对应测试。作者把任务限制在改动不超过 10 个代码文件、无需改构建的修复。两款工具都用 Claude Sonnet 5.5，每题各跑三次，时限和判分条件相同，改动验收测试的运行不能算通过。</p>

<p lang="en">To run a round on your own repository, start with historical fixes you can verify with tests. Confirm that the same tests fail before the fix and pass after it. Start each tool at the fix commit’s parent and provide the commit message and the associated tests. The author kept tasks to fixes that touched at most 10 code files and required no build changes. Both tools used Claude Sonnet 5.5, ran each task three times, and shared the same time limit and grading rules. A run could only pass if it left the grading tests unchanged.</p>

<p lang="zh-CN">测试结束后，把通过的补丁打乱、去掉工具名称，用平时审查合并请求的标准逐个判定为原样合并、修改后合并或拒绝。汇总时用总运行次数做分母，分别记下测试通过率和原样可合并率。Garuda 的两项计数是 25/30 和 15/30，Claude Code 则是 24/30 和 11/30。作者报告的原样可合并率差异的配对 95% 区间跨过零，这组任务上两款工具的差距仍不确定。</p>

<p lang="en">After testing, shuffle the passing patches and hide the tool names. Apply your usual pull request review standard and mark each patch as ready to merge as written, mergeable after edits, or rejected. Use all runs as the denominator for both the test pass rate and the rate of patches ready to merge as written. Garuda recorded 25/30 and 15/30 on those measures, while Claude Code recorded 24/30 and 11/30. The author’s paired 95% interval for the difference in merge-ready rates crosses zero, leaving the gap between the tools uncertain on these tasks.</p>
