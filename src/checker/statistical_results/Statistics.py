from abc import ABC
from typing import Dict

from src.runner.Settings import Settings


class Statistics(ABC):

    def __init__(self, settings: Settings, problem: str, program: str = ''):
        self.data: Dict = {'Problem': problem if problem != '' else 'Overall', 'Program': program,
                           'Settings': settings, 'LLM': settings.llm_model,
                           'Independent queries': settings.independent_queries,
                           'Incremental prompting': settings.incremental_prompting,
                           'Check fixed program': settings.check_fixed_program,
                           'Percentage of testcases for validation': settings.percentage_for_validation,
                           'Check fixes': settings.check_fixes, 'Max attempts': settings.max_attempts}

    def __str__(self) -> str:
        self.compute()
        return '\n'.join(self.data.values())

    def csv_header(self):
        return list(self.data.keys())

    def as_csv(self):
        self.compute()
        return list(self.data.values())

    def compute(self):
        pass

    def merge(self, other_stats: 'Statistics') -> 'Statistics':
        assert self.data['Settings'] == other_stats.data['Settings']
        assert self.data['Problem'] == other_stats.data['Problem']
        assert self.data['Program'] == other_stats.data['Program']
        self.compute()
        other_stats.compute()
        result = Statistics(self.data['Settings'], self.data['Problem'], self.data['Program'])
        result.data = self.data.copy()
        result.data.update(other_stats.data)
        return result
