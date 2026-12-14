---
category: "coding"
summaryEn: "A developer’s account of 799 successful calls for 400 summaries shows why paid API batches should save results as they arrive and retry individual failures."
summaryZh: "一名开发者报告称，400 份摘要产生了 799 次成功调用。这个案例说明付费 API 批处理为何应逐项保存结果、只重试失败项。"
tags: ["python", "asyncio", "api"]
titleEn: "A 400-item batch made 799 successful API calls: where retries went wrong"
titleZh: "400 份摘要产生 799 次成功调用：整批重试的代价"
blocks: [{"kind": "notice", "text": {"en": "This example simulates calls locally; it does not contact an API or demonstrate billing behavior.", "zh": "示例在本地模拟调用，不会请求 API，也不能证明实际计费行为。"}, "title": {"en": "Scope", "zh": "示例范围"}}, {"code": "import asyncio\nimport json\nfrom pathlib import Path\n\nCHECKPOINT = Path(\"summaries.json\")\nattempts = {}\n\n\nasync def summarize(item_id):\n    attempts[item_id] = attempts.get(item_id, 0) + 1\n    await asyncio.sleep(0)\n    if item_id == \"doc-2\" and attempts[item_id] == 1:\n        raise RuntimeError(\"simulated failure\")\n    return f\"summary for {item_id}\"\n\n\nasync def run_item(item_id, saved):\n    try:\n        result = await summarize(item_id)\n    except Exception as exc:\n        print(f\"failed {item_id}: {exc}\")\n        return item_id\n\n    saved[item_id] = result\n    CHECKPOINT.write_text(json.dumps(saved, indent=2), encoding=\"utf-8\")\n    print(f\"saved {item_id}\")\n    return None\n\n\nasync def main():\n    saved = json.loads(CHECKPOINT.read_text(encoding=\"utf-8\")) if CHECKPOINT.exists() else {}\n    pending = [item_id for item_id in (\"doc-1\", \"doc-2\", \"doc-3\") if item_id not in saved]\n\n    for attempt in range(1, 3):\n        if not pending:\n            break\n        print(f\"attempt {attempt}: {', '.join(pending)}\")\n        results = await asyncio.gather(*(run_item(item_id, saved) for item_id in pending))\n        pending = [item_id for item_id in results if item_id is not None]\n\n    print(f\"remaining failures: {pending}\")\n\n\nif __name__ == \"__main__\":\n    asyncio.run(main())", "file": "batch_retry.py", "kind": "code", "language": "python", "title": {"en": "Save results and retry failed IDs", "zh": "保存结果并重试失败 ID"}}]
type: "tutorials"
version: "Python asyncio；TaskGroup 适用于 Python 3.11 及以上"
verified: "2026-12-15"
status: "current"
tested: false
editorial: {"score": 81, "tier": "standard", "audience": "core"}
published: "2026-12-15T00:02:35+08:00"
sources: [{"title": "asyncio.gather return_exceptions: 400 Claude Calls, 799 Paid For", "url": "https://dev.to/ji_ai/asynciogather-returnexceptions-400-claude-calls-799-paid-for-2pna"}]
---
<p lang="zh-CN">400 份摘要全部生成后，批处理仍可能产生重复的付费请求。jidonglab 在一篇复盘中写道，其任务的一次调用失败后，整批重试与仍在运行的旧任务重叠，最终得到 799 次成功的 API 调用，却只使用了 400 份结果。这是作者报告的经历，费用和调用记录未经独立验证。</p>

<p lang="en">A batch can produce all 400 requested summaries and still run duplicate paid requests. In a postmortem, jidonglab reports that one failed call triggered a whole-batch retry while tasks from the first attempt were still running. The job ultimately made 799 successful API calls but used only 400 results. Those counts and costs are the author’s account; they have not been independently verified.</p>

<p lang="zh-CN">关键在于重试边界：作者引用的 Python 文档说明，<code>asyncio.gather</code> 默认在某个任务抛出异常时向等待者传播异常，但不会因此取消其他任务。如果重试循环立刻重新创建整批请求，第一次的其他请求可能与新一轮同时执行。</p>

<p lang="en">The retry boundary matters. As the author’s quotation from the Python documentation explains, <code>asyncio.gather</code> propagates an exception to its caller by default without cancelling the other tasks. If a retry loop immediately creates the whole batch again, requests from the first attempt can overlap with the new ones.</p>

<p lang="zh-CN">下方示例让每项调用保留自己的 ID：成功后立即写入 <code>summaries.json</code>，失败则把 ID 送回重试列表。用 Python 运行示例文件；从没有该检查点文件的目录开始时，第一轮的 <code>doc-2</code> 会模拟失败，第二轮只重试它。预期最后输出 <code>remaining failures: []</code>，文件中有三个 ID 对应的结果。再次运行时，已保存的 ID 不会重新提交。</p>

<p lang="en">The example below keeps an ID with each call: a successful result is written to <code>summaries.json</code> immediately, while a failed ID goes back on the retry list. Run the example file with Python from a directory without that checkpoint file. On the first attempt, <code>doc-2</code> fails in the simulation; the second attempt retries only that ID. The expected final line is <code>remaining failures: []</code>, and the file contains results for all three IDs. On a subsequent run, saved IDs are not submitted again.</p>

<p lang="zh-CN">逐项保存能避免重新提交已有结果的项目；对于结果状态不明的请求，仍需结合 API 的计费规则和幂等机制处理，不能假定重试不会重复计费。示例使用本地文件演示检查点，实际部署还需考虑进程中断时的持久化和并发写入。</p>

<p lang="en">Saving individual results avoids resubmitting items whose results are already available. Requests whose outcome is unknown still need handling based on the API’s billing and idempotency rules; a retry is not automatically free of duplicate charges. The example uses a local file to illustrate checkpointing. A production system also needs to account for persistence across interruptions and concurrent writes.</p>

<p lang="zh-CN">如果目标是遇错后尽快停止整组工作，Python 3.11 及以上版本的 <code>asyncio.TaskGroup</code> 会在任务失败时取消同组任务。这与逐项收集错误、继续完成其他项目是不同选择；取消也不能保证已经发出的远程请求没有产生费用。</p>

<p lang="en">If the goal is to stop the group quickly after an error, <code>asyncio.TaskGroup</code> in Python 3.11 and later cancels sibling tasks when a task fails. That is a different choice from collecting errors per item and letting other items finish. Cancellation also cannot guarantee that an already submitted remote request incurred no charge.</p>
