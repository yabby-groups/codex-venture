# Model routing and emergency operation

All hosted Codex sessions use `scripts/model_router.py`. The allowlist contains only
`gpt-6-luna` and `gpt-6.1-terra`. Configuration must specify an allowed model;
unknown defaults, high and xhigh fail closed. No automatic model upgrade is performed.
The legacy `CODEX_MODEL` and `CODEX_ADVANCED_MODEL` remain supported under the same checks.
Set `CODEX_ECONOMY_MODEL`, `CODEX_QUALITY_MODEL`, their corresponding
`_REASONING_EFFORT` values and `CODEX_MAX_REASONING_EFFORT` explicitly after validating
provider support and editorial quality. Costs require dated provider-specific prices;
missing usage or prices are UNKNOWN. Stage receipts retain model, effort and usage.

News, daily, resources and ordinary reviews use the economy setting. Practices,
stories, weekly and strategy analysis use the quality setting. The first
`growth-demand` selection uses the economy setting. These assignments are a starting
policy; model availability alone does not demonstrate equivalent editorial quality.
The existing review and evidence gates remain in force.

`VENTURE_MAX_CALL_TOKENS` (default 100000) and `VENTURE_MAX_BATCH_TOKENS`
(default 300000) stop further work after observed consumption exceeds each limit,
even with unlimited daily quota. They cannot stop a provider mid-generation.
Reservations and SQLite lease recovery remain in effect; unknown usage is retained
for reconciliation and is not automatically retried.

For rollback, pause and drain work, preserve the database and deploy a known working
revision, keeping both model settings pinned to an allowed verified model and low
effort. Never restore the previous GPT-6.2 settings. Resume only after verifying
actual container configuration, provider response, and production receipts.
