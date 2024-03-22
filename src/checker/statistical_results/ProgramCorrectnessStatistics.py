from src.checker.statistical_results.Constants import Consts
from src.runner.Settings import Settings
from src.checker.statistical_results.Statistics import Statistics


class ProgramCorrectnessStatistics(Statistics):

    def __init__(self, settings: Settings, problem: str = '', program: str = ''):
        super().__init__(settings, problem, program)
        self.data[Consts.TESTCASES] = 0
        self.data[Consts.TESTED_PROGS] = 0
        self.data[Consts.CORRECT_PROGS] = 0
        self.data[Consts.CONSISTENT_PROG_PERCENT] = 0
        self.incorrect: int = 0
        self.data[Consts.CORRECT_PROG] = 0
        self.data[Consts.INCORRECT_PROG] = 0
        self.data[Consts.CORRECT_VARIANTS] = 0
        self.data[Consts.INCORRECT_VARIANTS] = 0

    def compute(self):
        correct = self.data[Consts.CORRECT_PROGS]
        self.data[Consts.CONSISTENT_PROG_PERCENT] = correct * 100 / self.data[Consts.TESTED_PROGS]
        self.data[Consts.CORRECT_VARIANTS] = correct - self.data[Consts.CORRECT_PROG]
        self.data[Consts.INCORRECT_VARIANTS] = correct - self.data[Consts.INCORRECT_PROG]

        for value in self.data.values():
            if isinstance(value, str) and value.isnumeric():
                assert int(value) >= 0
