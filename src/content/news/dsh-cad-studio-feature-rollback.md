---
category: "open-source"
summaryEn: "dsh-cad-studio connects DeepSeek Harness to FreeCAD and adds a 3D sidebar for inspecting changes to parametric parts such as brackets and enclosures."
summaryZh: "dsh-cad-studio 把 DeepSeek Harness 接到 FreeCAD，并提供 3D 侧栏，方便检查支架、外壳等参数化零件的改动。"
tags: ["dsh-cad-studio", "freecad", "parametric-modeling"]
titleEn: "dsh-cad-studio rolls back FreeCAD feature edits when recomputation fails"
titleZh: "dsh-cad-studio 修改 FreeCAD 特征，重算失败就回滚整表"
editorial: {"score": 72, "tier": "standard", "audience": "adjacent"}
published: "2026-11-30T03:33:42+08:00"
sources: [{"title": "STofone/dsh-cad-studio", "url": "https://github.com/STofone/dsh-cad-studio"}]
---
<p lang="zh-CN">想让 DeepSeek Harness 把外壳上的孔径改大一点，可以把孔定义为一条声明式建模特征，再让它修改这条特征。按照 STofone 的 dsh-cad-studio 仓库说明，插件会在单条特征变更后重算整个特征表。如果重算失败，整张表都会回滚。这种回滚适用于插件的声明式特征编辑。</p>

<p lang="en">To have DeepSeek Harness widen a hole in an enclosure, you can define the hole as a declarative modeling feature and ask the agent to edit that feature. According to STofone’s dsh-cad-studio repository, the plugin recomputes the full feature list after a single feature changes. If recomputation fails, it rolls back the entire list. That rollback applies to the plugin’s declarative feature edits.</p>

<p lang="zh-CN">插件通过外部进程 freecadcmd 做几何运算。改完尺寸后，可以在 DeepSeek Harness 的 Web 侧栏里转动模型、查看零件和特征。侧栏以查看和轻交互为主。项目采用 MIT 许可证。本文依据仓库文档，未运行建模流程。<a href="https://github.com/STofone/dsh-cad-studio">dsh-cad-studio 仓库</a></p>

<p lang="en">The plugin uses an external freecadcmd process for geometry operations. After changing a dimension, you can rotate the model and inspect its parts and features in the DeepSeek Harness web sidebar, which is designed for viewing and light interaction. The project uses the MIT license. This brief draws on the repository documentation and did not run the modeling workflow. <a href="https://github.com/STofone/dsh-cad-studio">dsh-cad-studio repository</a></p>
