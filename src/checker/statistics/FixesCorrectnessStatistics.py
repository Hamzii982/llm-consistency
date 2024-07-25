from src.checker.statistics.Constants import Consts
from src.checker.statistics.Statistics import Statistics
from src.checker.statistics.StatisticsType import StatisticsType
from src.runner.Settings import Settings


class FixesCorrectnessStatistics(Statistics):

    def __init__(self, settings: Settings, problem: str = '', program: str = ''):
        super().__init__(settings, problem, program)
        self.data[Consts.TESTED_FIXES] = -1
        self.data[Consts.CORRECT_FIXES] = -1
        self.data[Consts.GEN_FIXES] = -1
        self.data[Consts.CORRECT_FIXES_NO_TRANS] = -1
        self.data[Consts.CORRECT_FIXES_PERCENT] = -1
        self.data[Consts.CORRECT_FIXES_PROG] = -1
        self.data[Consts.CORRECT_FIXES_NO_TRANS_PROG] = -1
        self.data[Consts.INCORRECT_FIXES_PROG] = -1
        self.data[Consts.CORRECT_FIXES_VARIANTS] = -1
        self.data[Consts.CORRECT_FIXES_NO_TRANS_VARIANTS] = -1
        self.data[Consts.INCORRECT_FIXES_VARIANTS] = -1
        self.mandatory_keys += [Consts.TESTED_FIXES, Consts.CORRECT_FIXES_PERCENT]
        self.sum_keys += [Consts.TESTED_FIXES, Consts.GEN_FIXES, Consts.CORRECT_FIXES, Consts.CORRECT_FIXES_NO_TRANS,
                          Consts.CORRECT_FIXES_PROG, Consts.CORRECT_FIXES_NO_TRANS_PROG, Consts.INCORRECT_FIXES_PROG,
                          Consts.CORRECT_FIXES_VARIANTS, Consts.CORRECT_FIXES_NO_TRANS_VARIANTS,
                          Consts.INCORRECT_FIXES_VARIANTS]
        self.mean_keys += [Consts.CORRECT_FIXES_PERCENT]
        self.types.add(StatisticsType.FIXES_CORRECTNESS)
