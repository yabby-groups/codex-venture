---
category: "models"
summaryEn: "MobileNeTTT uses a 1.95-million-parameter network to estimate how soon a robot will pass visual features. The authors report testing the cue in simulation and on a lab robot."
summaryZh: "MobileNeTTT 用 195 万参数的网络估计小车还要多久经过视野中的特征。作者报告了仿真和实验室实车测试。"
tags: ["mobilenettt", "robotics", "edge-ai"]
titleEn: "MobileNeTTT gives a one-camera robot a time-to-pass cue"
titleZh: "单目小车可以靠「多久会经过」来避障吗？"
editorial: {"score": 68, "tier": "standard", "audience": "core"}
published: "2026-11-30T07:16:23+08:00"
sources: [{"title": "MobileNeTTT: a Lightweight DNN-based Time-To-Transit Estimator for Visual Navigation", "url": "https://arxiv.org/abs/2611.29454"}]
---
<p lang="zh-CN">MobileNeTTT 用一个 195 万参数的网络，从单目相机的整个视野估计小车按当前运动还要多久才会经过各处的视觉特征。预印本作者报告，他们在动态、空间布局复杂的场景中，通过仿真和实验室实车实验验证了这种时间估计可为避障导航提供线索。论文摘要称，该网络可在边缘硬件上实时运行。<a href="https://arxiv.org/abs/2611.29454">arXiv v1 预印本</a></p>

<p lang="en">MobileNeTTT uses a 1.95-million-parameter network to estimate how soon a robot following its current motion will pass visual features across a single camera’s field of view. The preprint authors report that simulations and lab robot experiments in dynamic, spatially complex settings showed that this timing cue can support navigation around obstacles. The abstract says the network can run in real time on edge hardware. <a href="https://arxiv.org/abs/2611.29454">arXiv v1 preprint</a></p>

<p lang="zh-CN">给小车原型选方案时，可以先看控制模块需要什么。如果只需要粗粒度的避障和转向线索，经过时间可以作为候选输入。如果任务要输出以米为单位的距离或重建场景，就需要能提供这些结果的感知方案。作者称提供了代码、数据和视频。选板时仍需核对目标硬件上的延迟。<a href="https://arxiv.org/abs/2611.29454">论文入口</a></p>

<p lang="en">For a small robot prototype, start with what the controller needs. If it can steer and avoid obstacles using a coarse cue, time-to-transit is a candidate input. Tasks that need distances in meters or scene reconstruction require a perception system that supplies those outputs. The authors say code, data, and video are available. Board selection still depends on latency on the intended hardware. <a href="https://arxiv.org/abs/2611.29454">Paper page</a></p>
