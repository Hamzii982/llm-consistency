import os

from src.checker.CorrectnessChecker import CorrectnessChecker
from src.checker.statistical_results.FixesCorrectnessStatistics import FixesCorrectnessStatistics
from src.runner.Settings import Settings


class FixesCorrectnessChecker(CorrectnessChecker):

    def __init__(self, settings: Settings):
        super().__init__(settings)

    def type(self) -> str:
        return 'fixes_correctness'

    def check_program(self, program_path: str):
        pass

    def statistics_for_program(self, problem_path, program_path) -> FixesCorrectnessStatistics:
        stats = FixesCorrectnessStatistics(self.settings, os.path.basename(problem_path),
                                           os.path.basename(program_path))
        # TODO: implement
        return stats

    def summary(self, statistics: [FixesCorrectnessStatistics]) -> FixesCorrectnessStatistics:
        summary_stats = FixesCorrectnessStatistics(statistics[0].settings, statistics[0].problem)
        # TODO: implement
        return summary_stats
