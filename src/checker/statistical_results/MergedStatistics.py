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
            self.stats1.compute()
            self.stats2.compute()
            self.data.update(self.stats1.new_data())
            self.data.update(self.stats2.new_data())
