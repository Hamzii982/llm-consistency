from src.runner.Settings import Settings
from src.checker.statistical_results.Statistics import Statistics


class ConsistencyStatistics(Statistics):

    def __init__(self, settings: Settings, problem: str = '', program: str = ''):
        super().__init__(settings, problem, program)
        self.data['Tested variants'] = 0
        self.data['Consistent program (with/without trans)'] = 0
        self.data['Consistent program [%]'] = 0
        self.data['Consistent program (with trans)'] = 0
        self.data['Consistent program (removed trans)'] = 0
        self.data['Inconsistent program'] = 0
        self.data['Not applicable trans'] = 0
        self.data['Consistent fixes'] = 0
        self.data['Consistent fixes [%]'] = 0
        self.data['Inconsistent fixes'] = 0
        self.data['Invalid fixes'] = 0

    def compute(self):
        with_trans = self.data['Consistent program (with trans)']
        without_trans = self.data['Consistent program (removed trans)']
        self.data['Consistent program (with/without trans)'] = with_trans + without_trans
        self.data['Consistent program [%]'] = (with_trans + without_trans) * 100 / self.data['Tested variants']
        self.data['Consistent fixes [%]'] = self.data['Consistent fixes'] * 100 / self.data['Tested variants']

        for value in self.data.values():
            if isinstance(value, str) and value.isnumeric():
                assert int(value) >= 0

    def __str__(self):
        self.compute()
        return super().__str__()

    def as_csv(self):
        self.compute()
        return super().as_csv()
