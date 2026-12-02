---
category: "open-source"
summaryEn: "The author of pcb-auto reports generating an SHT30 board that passed its design rule check. A board order still depends on the fabrication files meeting the chosen board house’s requirements."
summaryZh: "pcb-auto 作者报告生成了一块通过设计规则检查的 SHT30 传感器板。下单前，还得按所选板厂的要求核对制造文件。"
tags: ["pcb-auto", "pcb", "hardware"]
titleEn: "pcb-auto reports zero DRC violations on a sensor board. What remains before ordering?"
titleZh: "pcb-auto 生成的传感器板通过了 DRC，下单前还要查什么？"
editorial: {"score": 70, "tier": "standard", "audience": "adjacent"}
published: "2026-12-02T08:12:48+08:00"
sources: [{"title": "XinwangTao/pcb-auto", "url": "https://github.com/XinwangTao/pcb-auto"}]
---
<p lang="zh-CN">陶鑫旺于 2026 年 11 月 26 日创建的 <a href="https://github.com/XinwangTao/pcb-auto">pcb-auto 仓库</a>记录了一次 SHT30 温湿度传感器板的生成。从一句中文需求出发，作者称流水线在 66 秒内生成了含 7 个器件的设计和 6 份文件，PCB 设计规则检查（DRC）报告零违规。README 把 Gerber 板层文件、BOM 物料清单和 PnP 贴装坐标列为项目的目标交付物，并标明构建环节需要 Windows。</p>

<p lang="en">In the <a href="https://github.com/XinwangTao/pcb-auto">pcb-auto repository</a>, created on November 26, 2026, Tao Xinwang reports generating an SHT30 temperature and humidity sensor board from a one-sentence prompt in Chinese. The run took 66 seconds, produced a seven-component design and six files, and reported zero PCB design rule check (DRC) violations. The README lists Gerber layer files, a bill of materials, and pick-and-place coordinates as intended outputs. The build step requires Windows.</p>

<p lang="zh-CN">零违规说明这份布局通过了该次运行所用的设计规则。下单前，还要按所选板厂的工艺要求核对制造文件。如果要委托贴装，也要核对物料清单和贴装坐标。至于传感器能否正常读数，要等样板回来后通电验证。现有记录来自作者的 README，具体输出文件、板厂接单和实物测试仍待核实。</p>

<p lang="en">Zero violations means the layout passed the design rules used in that run. Before placing an order, check the fabrication files against the chosen board house’s requirements. If you’re ordering assembly, check the parts list and placement coordinates too. Once the prototype arrives, power it up and check that the sensor reports readings. The run is documented in the author’s README. The individual output files, board-house acceptance, and hardware results remain unverified.</p>
