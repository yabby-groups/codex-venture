---
category: "models"
summaryEn: "A sender-history lookup nearly matched a 456-feature model on Elliptic2's random split. The same diagnostic on Elliptic++ found a much wider gap."
summaryZh: "在 Elliptic2 的随机切分中，发送方历史查表的得分接近使用 456 个特征的模型。同样的诊断用在 Elliptic++ 上，两者差距明显得多。"
tags: ["benchmarks", "aml", "graph-learning"]
titleEn: "A sender lookup nearly matched a 456-feature model on Elliptic2"
titleZh: "在 Elliptic2 上，查发送方历史几乎追平了 456 特征模型"
editorial: {"score": 77, "tier": "standard", "audience": "adjacent"}
published: "2026-11-29T22:45:43+08:00"
sources: [{"title": "Who Sent It or How It Moved? Sender Shortcuts in Cryptocurrency Anti-Money-Laundering Benchmarks, Audited on Elliptic2 and Elliptic++", "url": "https://arxiv.org/abs/2611.29744"}]
---
<p lang="zh-CN">在比特币反洗钱基准 Elliptic2 的标准随机切分中，只查发送方历史的基线就拿到了 0.954 的 PR-AUC，接近使用 456 个特征的梯度提升模型的 0.975。预印本作者发现，同样的诊断用在 Elliptic++ 上，查表基线只有 0.340，完整模型则达到 0.986。<a href="https://arxiv.org/abs/2611.29744">反洗钱基准预印本</a></p>

<p lang="en">On the standard random split of Elliptic2, a Bitcoin anti-money-laundering benchmark, a sender-history lookup scored 0.954 PR-AUC, close to 0.975 for a gradient-boosted model with 456 features. The preprint authors found a much wider gap on Elliptic++ using the same diagnostic. The lookup scored 0.340 and the full model reached 0.986. <a href="https://arxiv.org/abs/2611.29744">AML benchmark preprint</a></p>

<p lang="zh-CN">如果上线任务是识别训练时没见过的发送方，评估时可以先跑一个发送方历史查表基线，再按发送方分组切分，检查训练集和测试集之间是否有身份重叠。作者在 Elliptic2 上留出发送方后报告了 0.746 的 PR-AUC。把随机切分和按发送方留出的结果一并报告，能看出测试是否给了模型利用已见发送方的机会。</p>

<p lang="en">If the deployment task involves senders unseen during training, start with a sender-history lookup, then split by sender and check for identity overlap between training and test data. The authors report a PR-AUC of 0.746 on Elliptic2 with senders held out. Reporting the random and sender-disjoint splits together shows how much the test setup may reward familiarity with previously seen senders.</p>
