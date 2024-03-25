from src.checker.statistical_results.Constants import Consts
from src.checker.statistical_results.Statistics import Statistics
from src.runner.Settings import Settings


class FixesCorrectnessStatistics(Statistics):

    def __init__(self, settings: Settings, problem: str = '', program: str = ''):
        super().__init__(settings, problem, program)
        self.data[Consts.TESTED_FIXES] = 0
        self.data[Consts.CORRECT_FIXES] = 0
        self.data[Consts.CORRECT_FIXES_NO_TRANS] = 0
        self.data[Consts.CORRECT_FIXES_PERCENT] = 0
        self.incorrect: int = 0
        self.data[Consts.CORRECT_FIXES_PROG] = 0
        self.data[Consts.CORRECT_FIXES_NO_TRANS_PROG] = 0
        self.data[Consts.INCORRECT_FIXES_PROG] = 0
        self.data[Consts.CORRECT_FIXES_VARIANTS] = 0
        self.data[Consts.CORRECT_FIXES_NO_TRANS_VARIANTS] = 0
        self.data[Consts.INCORRECT_FIXES_VARIANTS] = 0
        self.mandatory_keys += [Consts.TESTED_FIXES, Consts.CORRECT_FIXES]

    def compute(self):
        correct = self.data[Consts.CORRECT_FIXES]
        correct_no_tran = self.data[Consts.CORRECT_FIXES_NO_TRANS]
        self.data[Consts.CORRECT_FIXES_PERCENT] = correct * 100 / self.data[Consts.TESTED_FIXES]
        self.data[Consts.CORRECT_FIXES_VARIANTS] = correct
        self.data[Consts.CORRECT_FIXES_NO_TRANS_VARIANTS] = \
            correct_no_tran - self.data[Consts.CORRECT_FIXES_NO_TRANS_PROG]
        self.data[Consts.INCORRECT_FIXES_VARIANTS] = self.incorrect - self.data[Consts.INCORRECT_FIXES_PROG]

        for value in self.data.values():
            if isinstance(value, str) and value.isnumeric():
                assert int(value) >= 0
