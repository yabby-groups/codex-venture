---
category: "open-source"
summaryEn: "A small C99 library describes how 3DS homebrew can train a gesture classifier from player input or load weights trained on a PC."
summaryZh: "一个小型 C99 库让 3DS 自制程序可以用玩家输入训练手势分类器，也支持加载电脑训练的权重。"
tags: ["nintendo-3ds", "machine-learning", "c99"]
titleEn: "A 3DS library learns gestures from the player’s own movements"
titleZh: "这个 3DS 库让掌机用玩家的动作学习手势"
type: "open-source"
version: "Repository README, verified 2026-12-17"
verified: "2026-12-17"
status: "current"
tested: false
project: "1d0153b2792eb339bd47d2b6030e91d0e3484b5562c8e79a8ab928665394c066"
editorial: {"score": 72, "tier": "standard", "audience": "adjacent"}
published: "2026-12-17T22:00:49+08:00"
sources: [{"title": "0xPayne/mlp3ds", "url": "https://github.com/0xPayne/mlp3ds"}]
---
<p lang="zh-CN">一台老款 Nintendo 3DS 也能根据玩家提供的动作样本训练手势识别器。开源项目 <a href="https://github.com/0xPayne/mlp3ds">mlp3ds</a> 的作者介绍，这个 C99 库可以在掌机上训练和运行小型神经网络；项目示例包括陀螺仪手势和触屏手写数字识别。</p>

<p lang="en">An Old Nintendo 3DS can learn to recognize gestures from examples supplied by its player. The author of <a href="https://github.com/0xPayne/mlp3ds">mlp3ds</a> describes the open-source C99 library as a way to train and run small neural networks on the handheld, with examples for gyroscope gestures and touchscreen digits.</p>

<p lang="zh-CN">库使用多层感知机：输入是固定数量的浮点数，例如 60 个陀螺仪读数或一幅 784 像素的图画，输出是预先定义的各个类别的分数。开发者也可以在电脑上用 PyTorch 或 Keras 训练，再把权重加载到掌机。README 称库只依赖 C 标准库和 libm，代码采用 MIT 许可；这些能力来自项目文档，尚未经本站运行验证。</p>

<p lang="en">The library uses a multilayer perceptron: it accepts a fixed number of floating-point inputs, such as 60 gyroscope readings or the 784 pixels of a drawing, and returns a score for each predefined class. Developers can also train on a PC with PyTorch or Keras and load the weights on the handheld. The README says the library depends only on the C standard library and libm; its code is MIT-licensed. These capabilities are described in the project documentation and have not been tested by our editors.</p>
