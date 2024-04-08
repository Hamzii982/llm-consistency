from src.checker.statistical_results.Constants import Consts
from src.runner.Settings import Settings
from src.checker.statistical_results.Statistics import Statistics


class ConsistencyStatistics(Statistics):

    def __init__(self, settings: Settings, problem: str = '', program: str = ''):
        super().__init__(settings, problem, program)
        self.data[Consts.VARIANTS] = -1
        self.data[Consts.CONSISTENT_PROG] = -1
        self.data[Consts.CONSISTENT_PROG_PERCENT] = -1
        self.data[Consts.CONSISTENT_PROG_TRANS] = -1
        self.data[Consts.CONSISTENT_PROG_NO_TRANS] = -1
        self.data[Consts.INCONSISTENT_PROG] = -1
        self.data[Consts.NOT_APPLICABLE] = -1
        self.data[Consts.CONSISTENT_FIXES] = -1
        self.data[Consts.CONSISTENT_FIXES_PERCENT] = -1
        self.data[Consts.INCONSISTENT_FIXES] = -1
        self.data[Consts.INVALID_FIXES] = -1
        self.mandatory_keys += [Consts.VARIANTS, Consts.CONSISTENT_PROG_PERCENT, Consts.CONSISTENT_FIXES_PERCENT]
        self.summary_keys += [Consts.VARIANTS, Consts.CONSISTENT_PROG_TRANS, Consts.CONSISTENT_PROG_NO_TRANS,
                              Consts.INCONSISTENT_PROG, Consts.NOT_APPLICABLE, Consts.CONSISTENT_FIXES,
                              Consts.INCONSISTENT_FIXES, Consts.INVALID_FIXES]

    def compute(self):
        with_trans = self.data[Consts.CONSISTENT_PROG_TRANS]
        without_trans = self.data[Consts.CONSISTENT_PROG_NO_TRANS]
        variants = self.data[Consts.VARIANTS]
        self.data[Consts.CONSISTENT_PROG] = with_trans + without_trans
        self.data[Consts.CONSISTENT_PROG_PERCENT] = (with_trans + without_trans) * 100 / variants
        self.data[Consts.CONSISTENT_FIXES_PERCENT] = self.data[Consts.CONSISTENT_FIXES] * 100 / variants

        self.check_non_negative()
        self.check_percentage()
