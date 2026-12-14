"""Fail-closed model selection for every hosted Codex invocation."""
import os

ALLOWED = frozenset({'gpt-6-luna', 'gpt-6.1-terra'})
EFFORTS = ('none', 'minimal', 'low', 'medium')
QUALITY_TASKS = frozenset({'weekly', 'practices', 'stories', 'growth-demand', 'analytics-review'})


def route(task, stage=None):
    quality = task in QUALITY_TASKS and (stage != 'editorial-selection' or task != 'growth-demand')
    prefix = 'CODEX_QUALITY' if quality else 'CODEX_ECONOMY'
    legacy = 'CODEX_ADVANCED' if quality and os.getenv('CODEX_ADVANCED_MODEL') else 'CODEX'
    model = os.getenv(prefix + '_MODEL') or os.getenv(legacy + '_MODEL')
    effort = os.getenv(prefix + '_REASONING_EFFORT') or os.getenv(legacy + '_REASONING_EFFORT') or 'low'
    maximum = os.getenv('CODEX_MAX_REASONING_EFFORT') or 'medium'
    if model not in ALLOWED:
        raise ValueError('Model must be explicitly configured as an allowed model')
    if maximum not in EFFORTS or effort not in EFFORTS or EFFORTS.index(effort) > EFFORTS.index(maximum):
        raise ValueError('Reasoning effort exceeds allowed maximum')
    return {'model': model, 'effort': effort, 'tier': 'L2' if model == 'gpt-6.1-terra' else 'L1'}
