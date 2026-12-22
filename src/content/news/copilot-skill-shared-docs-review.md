---
category: "coding"
summaryEn: "GitHub technical writer Laura Coursen uses a skill to find pages affected by shared snippets, while keeping the review itself human."
summaryZh: "GitHub 技术写作者用 skill 找出共享片段影响的页面，再由自己完成审阅。"
tags: ["github-copilot", "skills"]
titleEn: "A Copilot skill finds the pages behind a one-file docs change"
titleZh: "只改一个文档片段，Copilot skill 帮忙找出要审的页面"
editorial: {"score": 69, "tier": "standard", "audience": "core"}
published: "2026-12-22T16:00:15+08:00"
sources: [{"title": "These are the Copilot skills GitHub employees use every day", "url": "https://blog.github.com/ai-and-ml/github-copilot/these-are-the-copilot-skills-github-employees-use-every-day"}]
---
<p lang="zh-CN">改动一个被多篇文档复用的片段时，拉取请求可能只显示一个文件，却无法直接告诉审阅者还要检查哪些页面。GitHub 技术写作者 Laura Coursen 为此制作了一个 Copilot skill，用来查找并打开需要检查的页面；页面内容仍由她自己审阅。这个做法出现在 Ashley Wolf 于 12 月 21 日发表的 GitHub 博客文章中。</p>

<p lang="en">A pull request that changes one shared documentation snippet may show only one file, leaving reviewers to find every page where it appears. GitHub technical writer Laura Coursen created a Copilot skill to find and open the pages she needs to check, while keeping the review itself in human hands. Ashley Wolf describes the approach in a GitHub blog post published on December 21.</p>

<p lang="zh-CN">文章还给出了一个更小的入门示例：在可信仓库的本地 Copilot 会话中创建 skill，让它只根据用户提供的路径，将文件分为文章、共享片段或需要人工检查三类。示例要求不使用工具，因此适合练习路径分类；它并不追踪片段引用，也不等同于 Coursen 使用的完整技能。</p>

<p lang="en">The post also offers a smaller starting example: create a skill in a local Copilot session in a trusted repository that classifies supplied paths as articles, shared snippets, or items needing a manual check. The example instructs Copilot not to use tools. It is an exercise in path classification, not a reference finder or a reproduction of Coursen’s full skill.</p>
