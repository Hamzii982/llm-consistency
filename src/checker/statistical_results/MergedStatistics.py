from typing import Dict

from src.checker.statistical_results.Statistics import Statistics
from src.runner.Settings import Settings


class MergedStatistics(Statistics):

    def __init__(self, settings: Settings, problem: str, program: str, stats1: Statistics, stats2: Statistics):
        super().__init__(settings, problem, program)
        self.stats1 = stats1
        self.stats2 = stats2

    def __str__(self) -> str:
        return '\n'.join(self.data.values())

    def compute(self):
        if not self.already_computed_summary:
            old_data1 = self.stats1.data.copy()
            old_data2 = self.stats2.data.copy()
            self.stats1.compute()
            self.stats2.compute()
            self.data.update(self.new_data(old_data1, self.stats1.data))
            self.data.update(self.new_data(old_data2, self.stats2.data))

    @staticmethod
    def new_data(old_data: Dict, update_data: Dict) -> Dict:
        return dict([(key, update_data[key]) for key in update_data.keys() if update_data[key] != old_data[key]])
