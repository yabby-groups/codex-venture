---
category: "coding"
summaryEn: "One developer’s $377.78 Bedrock service-line bill, including fine-tuning and other model calls, was covered by credits. Claude calls appeared separately without offsets."
summaryZh: "一位开发者的 377.78 美元 Bedrock 服务行账单包含微调和其他模型调用，全部被赠金抵扣；Claude 调用却列在其他服务行且没有对应抵扣。"
tags: ["amazon-bedrock", "fine-tuning", "costs"]
titleEn: "Credits covered $377.78 in Bedrock usage, but left Claude calls uncovered"
titleZh: "赠金抵扣了 377.78 美元 Bedrock 用量，Claude 调用仍有费用"
type: "workflows"
version: "2026-07–2026-12-15 account records"
verified: "2026-12-17"
status: "current"
tested: false
editorial: {"score": 67, "tier": "standard", "audience": "core"}
published: "2026-12-17T00:04:36+08:00"
sources: [{"title": "I Own My Model Now. Here's the Bill.", "url": "https://dev.to/aws-builders/i-own-my-model-now-heres-the-bill-6ng"}]
---
<p lang="zh-CN">Chidozie Uzoegwu 公布的一份云账单显示，同一账户可以同时出现模型微调用量被赠金全额抵扣、其他模型调用仍有未抵扣费用的情况。作者称，2026 年 7 月至 12 月 15 日，Amazon Bedrock 服务行的用量为 377.78 美元，AWS Community Builder 赠金抵扣了同额费用；其中包括微调 Llama 3.3 70B 的训练、存储和推理，也包括少量 Nova 和 Titan 调用。12 月数字截至 15 日，仍为估算值。</p>

<p lang="en">A cloud bill shared by Chidozie Uzoegwu shows how credits can cover a fine-tuned model while other model calls remain uncovered in the same account. The author reports $377.78 in Amazon Bedrock service-line usage from July through December 15, 2026, offset in full by AWS Community Builder credits. That line includes training, storage and inference for a fine-tuned Llama 3.3 70B, as well as small Nova and Titan calls. The December figure is an estimate through the 15th.</p>

<p lang="zh-CN">要用同一思路核对预算，可在 Cost Explorer 选择需要检查的时间范围，按服务名称分别查看 Usage（用量）和 Credit（抵扣）记录。对每条服务行，将用量金额与带负号的抵扣金额相加，得到这两类记录相抵后的金额；还应另行核对剩余赠金及其有效期，再估算后续支出。若账单中还有其他调整，也需要纳入最终应付金额。</p>

<p lang="en">To check your own budget, select the period you want to review in Cost Explorer and examine Usage and Credit records by service name. For each service line, add the usage amount to the credit amount, retaining the credit’s negative sign, to find the balance after those two record types. Separately check your remaining credits and their expiry before estimating future spending. Include any other billing adjustments when calculating the final amount due.</p>

<p lang="zh-CN">Uzoegwu 的记录中，Claude 调用列在各自的服务名称下：7 月至 9 月分别产生 10.82、12.34 和 7.00 美元用量，均没有对应抵扣。作者估计，再做一次与 9 月相同的训练约需 91 美元。这些是单个账户的账单和估算，不能推断其他账户的赠金适用范围或训练成本；原始明细见<a href="https://dev.to/aws-builders/i-own-my-model-now-heres-the-bill-6ng">作者的账单记录</a>。</p>

<p lang="en">In Uzoegwu’s records, Claude calls appear under separate service names: usage was $10.82, $12.34 and $7.00 in July, August and September respectively, with no corresponding credits. The author estimates that repeating the September training run would cost about $91. These figures describe one account and cannot establish credit eligibility or training costs for others; see the <a href="https://dev.to/aws-builders/i-own-my-model-now-heres-the-bill-6ng">author’s bill</a> for the original breakdown.</p>
