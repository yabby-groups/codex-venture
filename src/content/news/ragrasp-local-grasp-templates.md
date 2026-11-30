---
category: "agents"
summaryEn: "RAGrasp adapts planar parallel-jaw grasping with examples collected at the target workstation. The authors reported 19 successes in 20 attempts on unseen objects in their tested setup."
summaryZh: "RAGrasp 用目标工位采集的范例适配平面平行夹爪抓取。在作者的实机设置中，未见物体的 20 次抓取尝试成功了 19 次。"
tags: ["robotics", "grasping", "retrieval"]
titleEn: "RAGrasp adapts robot grasps using examples from the new workstation"
titleZh: "机器人换工位，RAGrasp 用现场范例适配抓取"
editorial: {"score": 68, "tier": "standard", "audience": "vertical"}
published: "2026-11-30T14:15:49+08:00"
sources: [{"title": "RAGrasp: Geometry-Semantic Template Retrieval and Grasp Transfer", "url": "https://arxiv.org/abs/2610.04438"}]
---
<p lang="zh-CN">RAGrasp 用目标工位的相机、机器人和夹爪采集带抓取标注的彩色与深度图像。遇到新物体时，系统按几何与语义线索检索相似模板，再把模板中的抓法迁移过去。Shenzhe Zhu、Chengxiao He 和 Jan Harder 在 11 月 23 日修订的 arXiv 预印本 v2 中报告，在平面平行夹爪的实机试验里，见过的物体抓取成功 20/20 次，未见过的物体成功 19/20 次。</p>

<p lang="en">RAGrasp uses the camera, robot, and gripper at the target workstation to collect color and depth images annotated with grasps. When it encounters a new object, it retrieves a similar example using geometric and semantic cues and transfers the grasp. In the second version of their arXiv preprint, revised November 23, Shenzhe Zhu, Chengxiao He, and Jan Harder reported 20 successful grasps out of 20 on seen objects and 19 out of 20 on unseen objects in real-robot trials with planar parallel-jaw grasping.</p>

<p lang="zh-CN">换工位时，这套方案把适配工作放在现场采集和标注模板上，流程可以省去端到端重训。论文里的成功次数来自一套平面平行夹爪设置，两组各 20 次。若要判断自己的工位是否适合，试验可以沿用部署时的相机和夹爪采集模板，并单独统计未录入模板库的物体抓取成功率。</p>

<p lang="en">For a new workstation, the approach puts the adaptation work into collecting and labeling local templates and avoids end-to-end retraining. The reported counts cover one planar parallel-jaw setup, with 20 attempts in each group. To assess fit for another workstation, collect templates with the camera and gripper that will be deployed, then report the success rate separately for objects held out of the template library.</p>
