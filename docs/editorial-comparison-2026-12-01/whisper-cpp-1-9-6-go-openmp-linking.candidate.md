---
category: audio
summaryEn: The Go bindings now link directly against the GNU OpenMP runtime. The
  release also fixes WTS output in the CLI.
summaryZh: Go 绑定改为直接链接 GNU OpenMP 运行库，命令行工具也修正了 WTS 输出。
tags:
  - whisper-cpp
  - go
  - openmp
  - speech-recognition
titleEn: whisper.cpp 1.9.6 changes OpenMP linking for Go builds
titleZh: whisper.cpp 1.9.6 调整 Go 构建的 OpenMP 链接方式
published: "2026-11-26T23:34:19+08:00"
sources:
  - title: v1.9.6
    url: https://github.com/ggml-org/whisper.cpp/releases/tag/v1.9.6
updated: "2026-12-01"
---
<p lang="zh-CN">从源码构建 whisper.cpp 的 Go 绑定时，v1.9.6 将 cgo 链接参数从 <code>-fopenmp</code> 换成了 <code>-lgomp</code>，直接链接 GNU OpenMP 运行库。升级后如果卡在链接阶段，可以先确认链接器能否找到 <code>libgomp</code>。</p>

<p lang="en">In whisper.cpp v1.9.6, the Go bindings switch their cgo linker flag from <code>-fopenmp</code> to <code>-lgomp</code>, linking directly against the GNU OpenMP runtime. If your Go build from source fails at the linking step after the upgrade, check whether the linker can find <code>libgomp</code>.</p>

<p lang="zh-CN">这个版本于 2026 年 11 月 23 日发布，同时修正了命令行工具的 WTS 输出。如果后续脚本依赖该输出，可以用现有输入重新导出一次，检查脚本能否正常处理。项目也在发布工作流中加入了 API 和 ABI 检查，分别核对接口和二进制兼容性。<a href="https://github.com/ggml-org/whisper.cpp/releases/tag/v1.9.6">whisper.cpp 发布说明</a></p>

<p lang="en">The November 23, 2026 release also fixes the CLI’s WTS output. If a downstream script relies on that output, rerun an existing export to check that the script still handles it. The project also added API and ABI checks to its release workflow to check interface and binary compatibility. <a href="https://github.com/ggml-org/whisper.cpp/releases/tag/v1.9.6">whisper.cpp release notes</a></p>
