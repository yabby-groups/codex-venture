---
category: "open-source"
summaryEn: "Relaymates proposes line-by-line synchronization for people working with separate coding agents. Its reworked version has so far been tested on one computer, according to the author."
summaryZh: "relaymates 尝试让多人带着各自的编程 Agent 逐行同步代码；作者称重做后的版本目前只在一台电脑上测试过。"
tags: ["coding-agents", "collaboration", "real-time-sync"]
titleEn: "Relaymates tries live code sync for multiple coding agents, with single-computer testing so far"
titleZh: "relaymates 尝试为多个编程 Agent 实时同步代码，目前只测试过单机"
editorial: {"score": 65, "tier": "standard", "audience": "core"}
published: "2026-12-31T06:00:02+08:00"
sources: [{"title": "MickXie/relaymates", "url": "https://github.com/MickXie/relaymates"}]
---
<p lang="zh-CN">多人各自带着编程 Agent 修改同一个代码库时，relaymates 提出了一种同步方式：项目 README 称，它会逐行合并编辑，并立即同步到每个人的文件夹，无需文件锁或等待 Git 推送。这让协作发生在各自的工作目录里，而不是等一次提交后再交换修改。</p>

<p lang="en">When several people use their own coding agents on the same codebase, relaymates proposes a way to keep their working folders in sync. Its README says edits are merged line by line and appear in everyone’s folder immediately, without file locks or waiting for a Git push. The intended collaboration happens in each person’s working directory instead of waiting for changes to be exchanged through commits.</p>

<p lang="zh-CN">这个方案仍处于早期。作者表示，旧版曾在跨网络的三台电脑上运行；经过重做的当前版本至今只在一台电脑上测试，安全审查也尚未完成。项目建议只与信任的人合作，并用于可以承受丢失的项目。目前网页、命令输出和提示均为繁体中文。以上是对<a href="https://github.com/MickXie/relaymates">项目文档</a>的整理，编辑部未运行测试。</p>

<p lang="en">The project is still early. The author says an earlier version ran on three computers across networks, but the reworked version has so far been tested on only one computer, and a security review remains open. The project advises using it only with trusted people and on projects users can afford to lose. Its web page, command output and prompts are currently in Traditional Chinese. This account is based on the <a href="https://github.com/MickXie/relaymates">project documentation</a>; we have not run it.</p>
