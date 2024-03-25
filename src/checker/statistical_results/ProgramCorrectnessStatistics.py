from src.checker.statistical_results.Constants import Consts
from src.runner.Settings import Settings
from src.checker.statistical_results.Statistics import Statistics


class ProgramCorrectnessStatistics(Statistics):

    def __init__(self, settings: Settings, problem: str = '', program: str = ''):
        super().__init__(settings, problem, program)
        self.data[Consts.TESTCASES] = 0
        self.data[Consts.TESTED_PROGS] = 0
        self.data[Consts.CORRECT_PROGS] = 0
        self.data[Consts.CORRECT_PROGS_PERCENT] = 0
        self.incorrect: int = 0
        self.data[Consts.CORRECT_PROG] = 0
        self.data[Consts.INCORRECT_PROG] = 0
        self.data[Consts.CORRECT_VARIANTS] = 0
        self.data[Consts.INCORRECT_VARIANTS] = 0
        self.mandatory_keys += [Consts.TESTED_PROGS, Consts.CORRECT_PROGS]

    def compute(self):
        correct = self.data[Consts.CORRECT_PROGS]
        self.data[Consts.CONSISTENT_PROG_PERCENT] = max(0, correct * 100 / self.data[Consts.TESTED_PROGS])
        self.data[Consts.CORRECT_VARIANTS] = max(0, correct - self.data[Consts.CORRECT_PROG])
        self.data[Consts.INCORRECT_VARIANTS] = max(0, correct - self.data[Consts.INCORRECT_PROG])

        for value in self.data.values():
            if isinstance(value, int):
                assert value >= 0
