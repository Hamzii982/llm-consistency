from src.checker.statistical_results.Statistics import Statistics
from src.runner.Settings import Settings


class FixesCorrectnessStatistics(Statistics):

    def __init__(self, settings: Settings, problem: str, program: str = ''):
        super().__init__(settings, problem, program)

    def __str__(self):
        as_string = self.settings_info()
        return as_string

    def csv_header(self):
        return super().csv_header()

    def as_csv(self):
        return super().as_csv()
