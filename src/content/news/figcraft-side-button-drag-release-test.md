---
category: "coding"
summaryEn: "FigCraft’s side-button panning review surfaced a test case for overlapping inputs. Check the drag state while the pan is still active."
summaryZh: "给画布加侧键平移时，评审提出了一组容易漏测的操作。把它写成回归用例，检查平移尚未结束时，原来的拖拽是否已随松键结束。"
tags: ["figcraft", "ui-testing", "rust", "code-review"]
titleEn: "When a side button starts panning, does releasing the left button still end the drag?"
titleZh: "侧键开始平移后，松开左键还能结束原来的拖拽吗？"
blocks: [{"items": [{"en": "Start a primary-button drag and verify that it becomes active.", "zh": "按住主键开始拖拽，确认拖拽进入进行中状态。"}, {"en": "While holding the primary button, press a side button and verify that panning starts.", "zh": "继续按住主键，再按侧键，确认画布开始平移。"}, {"en": "Release the primary button first. Verify that the original drag ends while panning stays active.", "zh": "先松开主键，确认原来的拖拽已经结束，同时画布仍可平移。"}, {"en": "Release the side button. Verify that panning ends and the original drag stays ended.", "zh": "松开侧键，确认平移结束，原来的拖拽也没有恢复。"}], "kind": "steps", "title": {"en": "A regression test for overlapping inputs", "zh": "把交叉按键写成回归用例"}}]
type: "tutorials"
version: "FigCraft PR #2009 as described by Ashok Ram"
verified: "2026-12-12"
status: "current"
tested: false
editorial: {"score": 75, "tier": "standard", "audience": "adjacent"}
published: "2026-12-12T16:05:13+08:00"
sources: [{"title": "I wired up mouse buttons 4 and 5, and found a lost button release on the way", "url": "https://dev.to/ashokramsi/i-wired-up-mouse-buttons-4-and-5-and-found-a-lost-button-release-on-the-way-14a0"}]
---
<p lang="zh-CN">按住鼠标左键拖拽，中途再按侧键让画布开始平移，然后先松开左键。画布还能继续平移，但原来的拖拽应该在此时结束。Ashok Ram 给 FigCraft 加上侧键平移时，CodeRabbit 在评审中提出了这组按键顺序。</p>

<p lang="en">Start dragging with the left mouse button, press a side button to pan the canvas, then release the left button first. The pan can continue, but the original drag should end at that moment. CodeRabbit raised this sequence while reviewing Ashok Ram’s side-button panning change for FigCraft.</p>

<p lang="zh-CN">Ram 在复盘里说，他让两个侧键和中键共用同一个按键判断，平移逻辑和指针移到面板上时的松键处理都用它。他写的 <code>side_buttons_pan_like_the_middle_button</code> 测试覆盖两个侧键，分别在画布内外松开。据他报告，这项测试在原来的主分支上会失败，因为侧键根本推不动画布。<a href="https://dev.to/ashokramsi/i-wired-up-mouse-buttons-4-and-5-and-found-a-lost-button-release-on-the-way-14a0">阅读 Ram 的复盘</a></p>

<p lang="en">Ram writes that he used the same button check for the middle button and both side buttons, both in the panning logic and in the handler for releases over a panel. His <code>side_buttons_pan_like_the_middle_button</code> test covers both side buttons and releases inside and outside the canvas. He reports that it fails on the original main branch because the side buttons don’t move the canvas. <a href="https://dev.to/ashokramsi/i-wired-up-mouse-buttons-4-and-5-and-found-a-lost-button-release-on-the-way-14a0">Read Ram’s write-up</a></p>

<p lang="zh-CN">把评审意见改成回归测试时，分别断言拖拽和平移的状态。最有区分度的断言放在松开左键之后、松开侧键之前。仅检查最后画布停没停，会漏掉原拖拽结束得太晚的情况。下方步骤是根据 Ram 记录的评审意见整理的测试设计。</p>

<p lang="en">When turning the review comment into a regression test, assert the drag and pan states separately. The most revealing check comes after releasing the left button and before releasing the side button. Checking only that the canvas stops at the end can miss a drag that ended too late. The steps below are a proposed test design based on the review sequence Ram describes.</p>
