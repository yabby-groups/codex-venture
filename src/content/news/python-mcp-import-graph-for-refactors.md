---
category: "coding"
summaryEn: "Use a reverse import lookup to make a first-pass review list for a Python refactor. Django’s email backend shows when that list needs a second pass through configuration."
summaryZh: "用反向导入查询列出 Python 重构的首轮检查对象。Django 邮件后端的例子说明，什么时候还得翻一遍配置。"
tags: ["python", "mcp", "refactoring"]
titleEn: "Before a Python refactor, ask who imports the module"
titleZh: "改 Python 模块前，先查谁导入了它"
type: "workflows"
version: "Author test, 2026-11-17 · Python 3.13.5 · MCP Python SDK 2.3.0 · Django 6a8248f"
verified: "2026-12-04"
status: "current"
tested: false
editorial: {"score": 80, "tier": "standard", "audience": "core"}
published: "2026-12-04T00:00:25+08:00"
sources: [{"title": "Build an MCP server that answers questions about your codebase in about 100 lines of Python", "url": "https://dev.to/repowise/build-an-mcp-server-that-answers-questions-about-your-codebase-in-about-100-lines-of-python-3g5f"}]
---
<p lang="zh-CN">改一个共享 Python 模块前，可以先用 <code>who_imports</code> 列出直接导入它的模块，再把这些文件放进首轮检查清单。Raghav Chamadiya 为 repowise 写的 116 行 MCP 服务用 Python 标准库的 <code>ast</code> 读取源码中的导入语句，让编码助手可以查询这张关系图。需要看某个模块依赖什么时，用 <code>imports_of</code>。想找仓库里被导入最多的模块时，用 <code>most_imported</code>。<a href="https://dev.to/repowise/build-an-mcp-server-that-answers-questions-about-your-codebase-in-about-100-lines-of-python-3g5f">作者原文</a></p>

<p lang="en">Before changing a shared Python module, use <code>who_imports</code> to list its direct importers and put those files on your first review pass. In a 116-line MCP server published by Raghav Chamadiya for repowise, Python’s built-in <code>ast</code> module reads import statements from source and makes the resulting graph queryable by a coding agent. Use <code>imports_of</code> to see what a module imports and <code>most_imported</code> to find the repository’s most frequently imported modules. <a href="https://dev.to/repowise/build-an-mcp-server-that-answers-questions-about-your-codebase-in-about-100-lines-of-python-3g5f">Original write-up</a></p>

<p lang="zh-CN">作者在 2026 年 11 月 17 日用 Python 3.13.5、MCP Python SDK 2.3.0 和 Django 提交 <code>6a8248f</code> 做了测试，客户端环境是 Claude Code 2.1.288 和 Haiku 4.5。据作者记录，首次查询为 2,943 个 Python 文件建图花了 30–36 秒，随后查询约需 10 毫秒。对 <code>django.utils.deprecation</code> 的查询返回 83 个模块，与作者用 <code>git grep</code> 得到的集合一致。</p>

<p lang="en">Chamadiya’s November 17, 2026 test used Python 3.13.5, MCP Python SDK 2.3.0, and Django commit <code>6a8248f</code>, with Claude Code 2.1.288 and Haiku 4.5 on the client side. He reports that the first call took 30–36 seconds to build the graph across 2,943 Python files and that later queries took about 10 milliseconds. The query for <code>django.utils.deprecation</code> returned the same 83 modules he found with <code>git grep</code>.</p>

<p lang="zh-CN">改配置驱动的组件时，还要查设置和动态加载入口。Django 的默认邮件后端由设置中的字符串指定，作者的图里只看到了直接导入它的三个测试模块。重构这类组件时，可以先用查询结果定位显式导入，再按模块路径搜索配置和加载代码，把运行时引用补进清单。</p>

<p lang="en">For a component selected through configuration, also inspect the settings and the code that loads it. Django selects its default email backend from a string in settings, so Chamadiya’s graph surfaced only the three test modules that imported it directly. For this kind of refactor, start with the explicit importers, then search configuration and loading code for the module path to catch runtime references.</p>
