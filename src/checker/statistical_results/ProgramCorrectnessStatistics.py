from src.checker.statistical_results.Constants import Consts
from src.runner.Settings import Settings
from src.checker.statistical_results.Statistics import Statistics


class ProgramCorrectnessStatistics(Statistics):

    def __init__(self, settings: Settings, problem: str = '', program: str = ''):
        super().__init__(settings, problem, program)
        self.data[Consts.TESTCASES] = -1
        self.data[Consts.TESTED_PROGS] = -1
        self.data[Consts.CORRECT_PROGS] = -1
        self.data[Consts.CORRECT_PROGS_PERCENT] = -1
        self.data[Consts.CORRECT_PROG] = -1
        self.data[Consts.INCORRECT_PROG] = -1
        self.data[Consts.CORRECT_VARIANTS] = -1
        self.data[Consts.INCORRECT_VARIANTS] = -1
        self.mandatory_keys += [Consts.TESTED_PROGS, Consts.CORRECT_PROGS_PERCENT]
        self.summary_keys += [Consts.TESTED_PROGS, Consts.TESTCASES, Consts.CORRECT_PROGS, Consts.CORRECT_PROG,
                              Consts.INCORRECT_PROG]

    def compute(self):
        correct = self.data[Consts.CORRECT_PROGS]
        incorrect = self.data[Consts.TESTED_PROGS] - correct
        self.data[Consts.CORRECT_PROGS_PERCENT] = max(0, correct * 100 / self.data[Consts.TESTED_PROGS])
        self.data[Consts.CORRECT_VARIANTS] = max(0, correct - self.data[Consts.CORRECT_PROG])
        self.data[Consts.INCORRECT_VARIANTS] = max(0, incorrect - self.data[Consts.INCORRECT_PROG])

        self.check_non_negative()
        self.check_percentage()
