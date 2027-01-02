---
category: "coding"
summaryEn: "A few read-only Git checks can expose cleanup candidates before an agent removes a directory that contains irreplaceable local work."
summaryZh: "让代理清理磁盘前，先用只读 Git 命令查看目录状态和候选文件，避免把唯一一份本地工作当成构建产物。"
tags: ["git", "claude-code"]
titleEn: "Before an agent deletes build folders, check for work you cannot recreate"
titleZh: "让代理删除 build 文件夹前，先找出无法重建的文件"
blocks: [{"kind": "notice", "text": {"en": "A lockfile or requirements file is a clue that dependencies may be reproducible; it does not establish that every file in a directory can be recreated.", "zh": "锁文件或 requirements 文件只能提示依赖可能可以重建，不能证明目录里的每个文件都可以重建。"}, "title": {"en": "Check the contents", "zh": "先检查内容"}}]
type: "tutorials"
version: "Git 仓库；基于 BBT 于 2027-01-02 发布的资料"
verified: "2027-01-02"
status: "current"
tested: false
editorial: {"score": 76, "tier": "standard", "audience": "core"}
published: "2027-01-02T12:06:17+08:00"
sources: [{"title": "What can Claude Code safely delete to free disk space? Three rules tested, with osFoundry as the last check", "url": "https://dev.to/bbt_c84feb0f535/what-can-claude-code-safely-delete-to-free-disk-space-three-rules-tested-with-osfoundry-as-the-j3i"}]
---
<p lang="zh-CN">清理 <code>build</code> 目录前，先看看里面是否有唯一一份手写文件。作者 BBT 在四个小型测试项目中发现，按目录名删除时，一个未提交的图标和一个手写脚本都会丢失。这个结果来自作者构造的小规模测试，不能推断其他项目的损失率。</p>

<p lang="en">Before deleting a <code>build</code> directory, check whether it holds the only copy of something written by hand. In four small test projects, BBT found that cleanup based on directory names would remove an uncommitted icon and a handwritten script. Those results come from the author’s small constructed test and do not establish a loss rate for other projects.</p>

<p lang="zh-CN">在仓库根目录运行 <code>git ls-files -- build</code>，查看 Git 已跟踪的文件；再运行 <code>git check-ignore -v build</code>，检查该路径是否匹配忽略规则。两条命令都没有输出时，不要把目录当作可重建的构建产物：它可能包含 Git 从未保存过的工作。即使文件已被跟踪，也要确认所需提交确实可用。</p>

<p lang="en">From the repository root, run <code>git ls-files -- build</code> to see tracked files, then <code>git check-ignore -v build</code> to check whether that path matches an ignore rule. If neither command produces output, do not assume the directory is reproducible build output: it may contain work Git has never saved. Even for tracked files, confirm that the necessary commit is available.</p>

<p lang="zh-CN">接着用 <code>git clean -ndX</code> 预览被忽略的清理候选；<code>-n</code> 表示只预览，不删除。预览可能只显示目录名，因此还要展开检查内容。忽略规则也可能覆盖密钥、本地数据库或其他不该分享的数据。</p>

<p lang="en">Next, use <code>git clean -ndX</code> to preview ignored cleanup candidates; <code>-n</code> means nothing is deleted. The preview may show only a directory name, so inspect its contents as well. Ignore rules can also cover keys, local databases, and other data that should not be shared.</p>

<p lang="zh-CN">例如，检查 <code>build</code> 时，可用 <code>find build -type f -print</code> 列出普通文件，再用 <code>git ls-files -- build</code> 和 <code>git status --short --untracked-files=all -- build</code> 核对跟踪情况及本地修改。状态输出通常不列出被忽略的文件，因此仍须对照目录内容逐项检查。如果发现一份没有其他副本的手写脚本，就保留或先备份它；不要因为目录名叫 <code>build</code> 就删除。</p>

<p lang="en">For example, when checking <code>build</code>, use <code>find build -type f -print</code> to list regular files, then use <code>git ls-files -- build</code> and <code>git status --short --untracked-files=all -- build</code> to check tracked files and local changes. Status output normally omits ignored files, so compare it with the directory contents and inspect those files individually. If you find a handwritten script with no other copy, keep it or back it up first; the name <code>build</code> alone is no reason to delete it.</p>
