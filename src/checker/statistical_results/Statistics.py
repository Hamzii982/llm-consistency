from abc import ABC
from typing import Dict

from src.checker.statistical_results.Constants import Consts
from src.runner.Settings import Settings


class Statistics(ABC):

    def __init__(self, settings: Settings, problem: str, program: str = ''):
        self.data: Dict = {Consts.PROB: problem if problem != '' else Consts.OVERALL, Consts.PROG: program,
                           Consts.SETTINGS: settings, Consts.LLM: settings.llm_model,
                           Consts.IND: settings.independent_queries,
                           Consts.INC: settings.incremental_prompting,
                           Consts.CHECK_PROG: settings.check_fixed_program,
                           Consts.TESTCASES_PERCENT: settings.percentage_for_validation,
                           Consts.CHECK_FIXES: settings.check_fixes, Consts.ATTEMPTS: settings.max_attempts}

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
        assert self.data[Consts.SETTINGS] == other_stats.data[Consts.SETTINGS]
        assert self.data[Consts.PROB] == other_stats.data[Consts.PROB]
        assert self.data[Consts.PROG] == other_stats.data[Consts.PROG]
        self.compute()
        other_stats.compute()
        result = Statistics(self.data[Consts.SETTINGS], self.data[Consts.PROB], self.data[Consts.PROG])
        result.data = self.data.copy()
        result.data.update(other_stats.data)
        return result
