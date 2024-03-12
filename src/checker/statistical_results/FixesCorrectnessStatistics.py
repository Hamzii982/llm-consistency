from src.checker.statistical_results.Statistics import Statistics
from src.runner.Settings import Settings


class FixesCorrectnessStatistics(Statistics):

    def __init__(self, settings: Settings, problem: str = '', program: str = ''):
        super().__init__(settings, problem, program)
        self.data['Tested fixes (program + variants)'] = 0
        self.data['Correct fixes (program + variants)'] = 0
        self.data['Correct fixes (removed trans) (program + variants)'] = 0
        self.data['Correct fixes [%]'] = 0
        self.incorrect: int = 0
        self.data['Correct fixes program'] = 0
        self.data['Correct fixes (removed trans) program'] = 0
        self.data['Incorrect fixes program'] = 0
        self.data['Correct fixes variants'] = 0
        self.data['Correct fixes (removed trans) variants'] = 0
        self.data['Incorrect fixes variants'] = 0

    def compute(self):
        correct = self.data['Correct fixes (program + variants)']
        correct_no_tran = self.data['Correct fixes (removed trans) (program + variants)']
        self.data['Correct fixes [%]'] = correct * 100 / self.data['Tested fixes (program + variants)']
        self.data['Correct fixes variants'] = correct
        self.data['Correct fixes (removed trans) variants'] = correct_no_tran - self.data['Correct fixes '
                                                                                          '(removed trans) program']
        self.data['Incorrect fixes variants'] = self.incorrect - self.data['Incorrect fixes program']

        for value in self.data.values():
            if isinstance(value, str) and value.isnumeric():
                assert int(value) >= 0

    def __str__(self):
        self.compute()
        return super().__str__()

    def as_csv(self):
        self.compute()
        return super().as_csv()
