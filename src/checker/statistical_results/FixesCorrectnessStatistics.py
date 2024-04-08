from src.checker.statistical_results.Constants import Consts
from src.checker.statistical_results.Statistics import Statistics
from src.runner.Settings import Settings


class FixesCorrectnessStatistics(Statistics):

    def __init__(self, settings: Settings, problem: str = '', program: str = ''):
        super().__init__(settings, problem, program)
        self.data[Consts.TESTED_FIXES] = -1
        self.data[Consts.CORRECT_FIXES] = -1
        self.data[Consts.CORRECT_FIXES_NO_TRANS] = -1
        self.data[Consts.CORRECT_FIXES_PERCENT] = -1
        self.incorrect: int = -1
        self.data[Consts.CORRECT_FIXES_PROG] = -1
        self.data[Consts.CORRECT_FIXES_NO_TRANS_PROG] = -1
        self.data[Consts.INCORRECT_FIXES_PROG] = -1
        self.data[Consts.CORRECT_FIXES_VARIANTS] = -1
        self.data[Consts.CORRECT_FIXES_NO_TRANS_VARIANTS] = -1
        self.data[Consts.INCORRECT_FIXES_VARIANTS] = -1
        self.mandatory_keys += [Consts.TESTED_FIXES, Consts.CORRECT_FIXES_PERCENT]
        self.summary_keys += [Consts.TESTED_FIXES, Consts.CORRECT_FIXES, Consts.CORRECT_FIXES_NO_TRANS,
                              Consts.CORRECT_FIXES_PROG, Consts.CORRECT_FIXES_NO_TRANS_PROG,
                              Consts.INCORRECT_FIXES_PROG, Consts.INCORRECT_FIXES_VARIANTS]

    def compute(self):
        correct = self.data[Consts.CORRECT_FIXES]
        correct_no_tran = self.data[Consts.CORRECT_FIXES_NO_TRANS]
        self.data[Consts.CORRECT_FIXES_PERCENT] = (correct + correct_no_tran) * 100 / self.data[Consts.TESTED_FIXES]
        self.data[Consts.CORRECT_FIXES_VARIANTS] = correct
        self.data[Consts.CORRECT_FIXES_NO_TRANS_VARIANTS] = \
            correct_no_tran - self.data[Consts.CORRECT_FIXES_NO_TRANS_PROG]

        self.check_non_negative()
        self.check_percentage()
