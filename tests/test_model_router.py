import os
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from model_router import route


class RouterTest(unittest.TestCase):
    def test_routes_and_legacy(self):
        with patch.dict(os.environ, {'CODEX_MODEL': 'gpt-6-luna', 'CODEX_ADVANCED_MODEL': 'gpt-6.1-tererra'}, clear=True):
            self.assertEqual(route('news')['model'], 'gpt-6-luna')
            with self.assertRaises(ValueError):
                route('weekly')
        with patch.dict(os.environ, {'CODEX_ECONOMY_MODEL': 'gpt-6-luna', 'CODEX_QUALITY_MODEL': 'gpt-6.1-terra'}, clear=True):
            self.assertEqual(route('resource-sync')['tier'], 'L1')
            self.assertEqual(route('practices', 'editor')['tier'], 'L2')
            self.assertEqual(route('growth-demand', 'editorial-selection')['tier'], 'L1')

    def test_fail_closed(self):
        for env in ({}, {'CODEX_MODEL': 'gpt-6.2-sol'},
                    {'CODEX_MODEL': 'gpt-6-luna', 'CODEX_REASONING_EFFORT': 'high'},
                    {'CODEX_MODEL': 'gpt-6-luna', 'CODEX_MAX_REASONING_EFFORT': 'xhigh'}):
            with patch.dict(os.environ, env, clear=True), self.assertRaises(ValueError):
                route('news')


if __name__ == '__main__':
    unittest.main()

class CostTest(unittest.TestCase):
    def test_stage_cost_uses_each_model_and_unknown_stays_unknown(self):
        from model_cost import stage_cost
        from unittest.mock import patch
        rates = {'gpt-6-luna': {'input_per_million': 1, 'cached_input_per_million': 1,
                               'output_per_million': 2, 'cache_in_input': True,
                               'reasoning_in_output': True, 'currency': 'USD'},
                 'gpt-6.1-terra': {'input_per_million': 10, 'cached_input_per_million': 10,
                                   'output_per_million': 20, 'cache_in_input': True,
                                   'reasoning_in_output': True, 'currency': 'USD'}}
        stages = [{'sessions': 1, 'model': model, 'usage': {'input_tokens': 1000000, 'output_tokens': 0}}
                  for model in rates]
        with patch('model_cost.configured_price', side_effect=lambda provider, model, day: rates.get(model)):
            self.assertEqual(stage_cost(stages, 'venture', '2026-12-14'), {'amount': '11', 'currency': 'USD'})
            stages[0]['model'] = 'unknown'
            self.assertIsNone(stage_cost(stages, 'venture', '2026-12-14'))
