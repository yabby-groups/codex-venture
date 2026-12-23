---
category: "open-source"
summaryEn: "Incognito JVM shows how a Java application can replace explicitly labeled sensitive fields with typed tokens before sending a prompt. Version 0.1.0 currently requires a source build."
summaryZh: "Incognito JVM 展示了 Java 应用如何在发送提示词前，把明确标记的敏感字段替换成类型化令牌；0.1.0 目前需要从源码构建。"
tags: ["java", "spring-ai", "privacy"]
titleEn: "A Java tool puts typed tokens in place of sensitive prompt fields"
titleZh: "发送提示词前，先把敏感字段换成类型化令牌"
editorial: {"score": 69, "tier": "standard", "audience": "core"}
published: "2026-12-23T08:00:30+08:00"
sources: [{"title": "abrxu/incognito-jvm", "url": "https://github.com/abrxu/incognito-jvm"}]
---
<p lang="zh-CN">向模型发送发票内容前，Java 应用可以先把姓名、邮箱等已知敏感字段换成带类型的令牌，再把原值与令牌的映射留在应用内。开源项目 <a href="https://github.com/abrxu/incognito-jvm">Incognito JVM</a> 的 README 用一个 Spring AI 测试说明这一做法：测试显式标记五个合成字段，并检查传给 Spring AI 的内容包含五个不同令牌而不含原值。</p>

<p lang="en">Before sending invoice content to a model, a Java application can replace known sensitive fields such as names and email addresses with typed tokens, keeping the mapping to the original values inside the application. The README for <a href="https://github.com/abrxu/incognito-jvm">Incognito JVM</a> illustrates the approach with a Spring AI test: it explicitly labels five synthetic fields and checks that Spring AI receives five distinct tokens and none of the original values.</p>

<p lang="zh-CN">这个例子不需要检测模型，但只覆盖应用主动标记的字段，不能证明其他敏感信息都会被发现。项目还提供可选的本地个人信息检测，支持巴西葡萄牙语和英语；西班牙语规则无需模型文件，识别西班牙语姓名则有可选适配器。项目要求 Java 21 或更新版本；0.1.0 目前需要从源码构建，尚未发布到 Maven Central。以上为项目文档所述，未经本站运行验证。</p>

<p lang="en">The example needs no detection model, but it covers only fields the application explicitly labels; it does not establish that other sensitive information will be found. The project also offers optional local personal-data detection for Brazilian Portuguese and English. Spanish rules work without model files, while an optional adapter recognizes Spanish names. The project requires Java 21 or later, and version 0.1.0 currently must be built from source because its artifacts are not yet on Maven Central. These details come from the project documentation; we have not run the tool.</p>
