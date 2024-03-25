from src.checker.statistical_results.Constants import Consts
from src.runner.Settings import Settings
from src.checker.statistical_results.Statistics import Statistics


class ConsistencyStatistics(Statistics):

    def __init__(self, settings: Settings, problem: str = '', program: str = ''):
        super().__init__(settings, problem, program)
        self.data[Consts.VARIANTS] = 0
        self.data[Consts.CONSISTENT_PROG] = 0
        self.data[Consts.CONSISTENT_PROG_PERCENT] = 0
        self.data[Consts.CONSISTENT_PROG_TRANS] = 0
        self.data[Consts.CONSISTENT_PROG_NO_TRANS] = 0
        self.data[Consts.INCONSISTENT_PROG] = 0
        self.data[Consts.NOT_APPLICABLE] = 0
        self.data[Consts.CONSISTENT_FIXES] = 0
        self.data[Consts.CONSISTENT_FIXES_PERCENT] = 0
        self.data[Consts.INCONSISTENT_FIXES] = 0
        self.data[Consts.INVALID_FIXES] = 0
        self.mandatory_keys += [Consts.VARIANTS, Consts.CONSISTENT_PROG, Consts.INCONSISTENT_PROG,
                                Consts.CONSISTENT_FIXES, Consts.INCONSISTENT_FIXES, Consts.INVALID_FIXES]

    def compute(self):
        with_trans = self.data[Consts.CONSISTENT_PROG_TRANS]
        without_trans = self.data[Consts.CONSISTENT_PROG_NO_TRANS]
        variants = self.data[Consts.VARIANTS]
        self.data[Consts.CONSISTENT_PROG] = with_trans + without_trans
        self.data[Consts.CONSISTENT_PROG_PERCENT] = (with_trans + without_trans) * 100 / variants
        self.data[Consts.CONSISTENT_FIXES_PERCENT] = self.data[Consts.CONSISTENT_FIXES] * 100 / variants

        for value in self.data.values():
            if isinstance(value, str) and value.isnumeric():
                assert int(value) >= 0
