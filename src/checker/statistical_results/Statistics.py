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
        return '\n'.join(self.data.values())

    def csv_header(self):
        return list(self.data.keys())

    def as_csv(self):
        return list(self.data.values())
