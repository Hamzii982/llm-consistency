from src.runner.Settings import Settings
from src.checker.statistical_results.Statistics import Statistics


class ProgramCorrectnessStatistics(Statistics):

    def __init__(self, settings: Settings, problem: str = '', program: str = ''):
        super().__init__(settings, problem, program)
        self.data['Testcases'] = 0
        self.data['Tested fixed programs (program + variants)'] = 0
        self.data['Correct fixed programs (program + variants)'] = 0
        self.data['Correct fixed programs [%]'] = 0
        self.incorrect: int = 0
        self.data['Correct fixed program'] = 0
        self.data['Incorrect fixed program'] = 0
        self.data['Correct fixed variants'] = 0
        self.data['Incorrect fixed variants'] = 0

    def compute(self):
        correct = self.data['Correct fixed programs (program + variants)']
        self.data['Correct fixed programs [%]'] = correct * 100 / \
                                                  self.data['Tested fixed programs (program + variants)']
        self.data['Correct fixed variants'] = correct - self.data['Correct fixed program']
        self.data['Incorrect fixed variants'] = correct - self.data['Incorrect fixed program']

        for value in self.data.values():
            if isinstance(value, str) and value.isnumeric():
                assert int(value) >= 0

    def __str__(self):
        self.compute()
        return super().__str__()

    def as_csv(self):
        self.compute()
        return super().as_csv()
