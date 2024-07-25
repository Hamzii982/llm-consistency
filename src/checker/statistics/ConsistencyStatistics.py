from src.checker.statistics.Constants import Consts
from src.checker.statistics.StatisticsType import StatisticsType
from src.runner.Settings import Settings
from src.checker.statistics.Statistics import Statistics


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
        self.data[Consts.GEN_PAIRS] = -1
        self.data[Consts.GEN_PAIRS_PERCENT] = -1
        self.mandatory_keys += [Consts.VARIANTS, Consts.CONSISTENT_PROG_PERCENT, Consts.CONSISTENT_FIXES_PERCENT,
                                Consts.GEN_PAIRS_PERCENT]
        self.sum_keys += [Consts.VARIANTS, Consts.CONSISTENT_PROG, Consts.CONSISTENT_PROG_TRANS,
                          Consts.CONSISTENT_PROG_NO_TRANS, Consts.INCONSISTENT_PROG, Consts.NOT_APPLICABLE,
                          Consts.CONSISTENT_FIXES, Consts.INCONSISTENT_FIXES, Consts.INVALID_FIXES, Consts.GEN_PAIRS]
        self.mean_keys += [Consts.CONSISTENT_PROG_PERCENT, Consts.CONSISTENT_FIXES_PERCENT, Consts.GEN_PAIRS_PERCENT]
        self.types.add(StatisticsType.CONSISTENCY)
