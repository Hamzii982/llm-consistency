from abc import ABC
from typing import Dict, List

from src.checker.statistical_results.Constants import Consts
from src.runner.Settings import Settings
from src.utils import StatisticsUtils


class Statistics(ABC):

    def __init__(self, settings: Settings, problem: str, program: str = ''):
        self.data: Dict = {Consts.PROB: problem if problem != '' else Consts.OVERALL, Consts.PROG: program,
                           Consts.SETTINGS: settings, Consts.LLM: settings.llm_model,
                           Consts.IND: settings.independent_queries,
                           Consts.INC: settings.incremental_prompting,
                           Consts.CHECK_PROG: settings.check_fixed_program,
                           Consts.TESTCASES_PERCENT: settings.percentage_for_validation,
                           Consts.CHECK_FIXES: settings.check_fixes, Consts.ATTEMPTS: settings.max_attempts}
        self.mandatory_keys: List[Consts] = [Consts.PROB, Consts.PROG,  Consts.SETTINGS, Consts.CHECK_PROG,
                                             Consts.CHECK_FIXES, Consts.ATTEMPTS]
        self.summary_keys: List[Consts] = []
        self.already_computed_summary: bool = False

    def __str__(self) -> str:
        self.compute()
        return '\n'.join(self.data.values())

    def csv_header(self, minimal: bool = False):
        if not minimal:
            return list(self.data.keys())
        return [key for key in self.data.keys() if key in self.mandatory_keys]

    def as_csv(self, minimal: bool = False):
        self.compute()
        if not minimal:
            return list(self.data.values())
        return [self.data[key] for key in self.mandatory_keys]

    def compute(self):
        pass

    def check_non_negative(self):
        for value in self.data.values():
            if isinstance(value, int) or isinstance(value, float):
                assert value >= 0.0

    def add_summary(self, statistics: List['Statistics']):
        for key in self.summary_keys:
            self.data[key] = sum([s.data[key] for s in statistics])

    def merge(self, other_stats: 'Statistics') -> 'Statistics':
        assert self.data[Consts.SETTINGS] == other_stats.data[Consts.SETTINGS]
        assert self.data[Consts.PROB] == other_stats.data[Consts.PROB]
        assert self.data[Consts.PROG] == other_stats.data[Consts.PROG]
        self.compute()
        other_stats.compute()
        result = Statistics(self.data[Consts.SETTINGS], self.data[Consts.PROB], self.data[Consts.PROG])
        result.data = self.data.copy()
        result.data.update(other_stats.data)
        result.mandatory_keys = StatisticsUtils.unique(self.mandatory_keys + other_stats.mandatory_keys)
        return result
