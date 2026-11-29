---
category: "open-source"
summaryEn: "ComfyShop gives teammates a self-hosted web form for submitting ComfyUI image and video jobs, retrieving outputs, and rerunning jobs with previous parameters."
summaryZh: "ComfyShop 把 ComfyUI 工作流发布成自托管网页表单。同事可以提交图片或视频任务、找回成品，再用上一轮参数重跑。"
tags: ["comfyui", "self-hosting"]
titleEn: "ComfyShop lets teammates run ComfyUI workflows from a web form"
titleZh: "ComfyShop 让同事用网页表单跑 ComfyUI 工作流"
editorial: {"score": 70, "tier": "standard", "audience": "core"}
published: "2026-11-30T06:46:43+08:00"
sources: [{"title": "ComfyShop-ORG/ComfyShop", "url": "https://github.com/ComfyShop-ORG/ComfyShop"}]
---
<p lang="zh-CN">按 <a href="https://github.com/ComfyShop-ORG/ComfyShop">ComfyShop 项目文档</a>描述，工作流作者可以把调好的 ComfyUI 工作流发布成网页表单。同事填完参数就能提交图片或视频任务，再从执行记录里找回原始成品。要多试一版，可以沿用上一轮参数，只改需要调整的值。</p>

<p lang="en">According to the <a href="https://github.com/ComfyShop-ORG/ComfyShop">ComfyShop documentation</a>, workflow authors can publish a configured ComfyUI workflow as a web form. Teammates fill in the parameters, submit an image or video job, and retrieve the original output from the run history. To try another version, they can start with the previous run’s parameters and change what they need.</p>

<p lang="zh-CN">项目采用 MIT 许可证，数据库和媒体保存在团队自己的部署环境里。README 列出了空间内的 ComfyUI 工作机和 RunningHub 连接。本文依据项目文档，未运行部署，第二位用户的权限边界和工作机缺少自定义节点时的报错仍待验证。</p>

<p lang="en">The project uses the MIT license and keeps its database and media in the team’s deployment environment. The README lists ComfyUI workers and RunningHub connections as options within a workspace. This is a documentation-based account. Teammate permissions and the errors shown when a worker lacks a custom node remain untested.</p>
