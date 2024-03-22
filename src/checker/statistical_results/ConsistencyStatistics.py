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
        self.data['Inconsistent program'] = 0
        self.data['Not applicable trans'] = 0
        self.data['Consistent fixes'] = 0
        self.data['Consistent fixes [%]'] = 0
        self.data['Inconsistent fixes'] = 0
        self.data['Invalid fixes'] = 0

    def compute(self):
        with_trans = self.data[Consts.CONSISTENT_PROG_TRANS]
        without_trans = self.data[Consts.CONSISTENT_PROG_NO_TRANS]
        self.data[Consts.CONSISTENT_PROG] = with_trans + without_trans
        self.data[Consts.CONSISTENT_PROG_PERCENT] = (with_trans + without_trans) * 100 / self.data[Consts.VARIANTS]
        self.data['Consistent fixes [%]'] = self.data['Consistent fixes'] * 100 / self.data[Consts.VARIANTS]

        for value in self.data.values():
            if isinstance(value, str) and value.isnumeric():
                assert int(value) >= 0
