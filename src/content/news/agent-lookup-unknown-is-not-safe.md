---
category: "coding"
summaryEn: "CekPesan’s documented revision shows why agents need separate checks for number-format mismatches and the meaning of a missing record."
summaryZh: "CekPesan 的版本说明提供了两个值得加入 Agent 测试的检查：号码格式变体是否命中，以及未找到是否被误说成安全。"
tags: ["agents", "testing", "observability"]
titleEn: "An agent’s lookup returned no reports. That still meant unknown."
titleZh: "Agent 查到「没有举报」，结论仍然应该是未知"
type: "workflows"
version: "CekPesan v1–v2 documentation"
verified: "2026-12-14"
status: "current"
tested: false
editorial: {"score": 75, "tier": "standard", "audience": "core"}
published: "2026-12-14T16:07:00+08:00"
sources: [{"title": "My scam-checker agent said \"no reports\" for 4 known scam numbers. The tool never threw an error.", "url": "https://dev.to/herdin72/my-scam-checker-agent-said-no-reports-for-4-known-scam-numbers-the-tool-never-threw-an-error-3nb6"}]
---
<p lang="zh-CN">诈骗号码查询返回「没有举报」，不代表号码安全：查询可能只是因为格式不同而未命中。CekPesan 作者 Herdin 在项目说明中写道，第一版对号码使用精确字符串匹配；第二版加入 E.164 号码规范化，并把「未找到」解释为未知，而不是安全。</p>

<p lang="en">A scam-number lookup that returns “no reports” does not establish that a number is safe: a format mismatch may have prevented a match. CekPesan’s author, Herdin, says the first version used exact-string matching; the second normalized numbers to E.164 and treated “not found” as unknown rather than safe.</p>

<p lang="zh-CN">测试自己的查询工具时，可以先在隔离的测试数据库中为虚构号码 <code>+12025550123</code> 添加一条举报记录，再用下面的输入检查格式变体。这里假设工具已配置美国作为不带国际区号号码的默认地区；若没有地区上下文，本地格式不应被猜成某个国际号码。</p>

<p lang="en">To test your own lookup tool, first add a report for the fictional number <code>+12025550123</code> to an isolated test database, then check the format variants below. These expectations assume the tool is configured to interpret numbers without an international calling code as US numbers. Without that region context, it should not guess an international number from the local format.</p>

<ul><li><span lang="zh-CN"><code>+12025550123</code>：预期命中该举报记录。</span><span lang="en"><code>+12025550123</code>: expect the report to be found.</span></li><li><span lang="zh-CN"><code>+1 202-555-0123</code>：预期规范化后命中同一记录。</span><span lang="en"><code>+1 202-555-0123</code>: expect normalization to find the same report.</span></li><li><span lang="zh-CN"><code>(202) 555-0123</code>：有上述美国地区配置时，预期命中同一记录；没有地区上下文时，预期要求补充地区或返回无法确定。</span><span lang="en"><code>(202) 555-0123</code>: with the US region configured, expect the same report; without region context, expect a request for the region or an indeterminate result.</span></li><li><span lang="zh-CN"><code>+12025550124</code>：测试库中没有该号码时，预期返回未找到，而非安全。</span><span lang="en"><code>+12025550124</code>: if the number is absent from the test database, expect “not found,” not “safe.”</span></li></ul>

<p lang="zh-CN">还要单独检查 Agent 对未命中的转述。例如，工具返回未找到时，预期表述可以是「没有查到这号码的举报记录，无法据此确认安全」；「这个号码安全」则不应通过测试。Herdin 称项目演示使用虚构号码和 <code>.example</code> 域名。以上测试输入和预期是依据项目文档设计的示例，并非对作者四个案例的复测；现有材料也没有逐条展示这些案例的查询与修复结果。</p>

<p lang="en">Test the agent’s wording separately when a lookup misses. An acceptable response might be: “No reports were found for this number; that does not establish that it is safe.” “This number is safe” should fail the test. Herdin says the project demo uses fictional numbers and <code>.example</code> domains. The inputs and expectations above are examples designed from the documentation, not a rerun of the author’s four cases; the available material does not show each case’s lookup and corrected result.</p>
