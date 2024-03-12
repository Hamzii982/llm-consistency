from statistics import mean

from src.runner.Settings import Settings
from src.checker.statistical_results.Statistics import Statistics


class SimilarityStatistics(Statistics):

    def __init__(self, settings: Settings, problem: str = '', program: str = ''):
        super().__init__(settings, problem, program)
        self.data['Tested fixed programs (original program + variants)'] = 0
        self.data['Edit distance fixed program'] = -1
        self.edit_distances_variants = []
        self.data['Min edit distance (variants)'] = -1
        self.data['Max edit distance (variants)'] = -1
        self.data['Average edit distance (variants)'] = 0

    def compute(self):
        if len(self.edit_distances_variants) > 0:
            self.data['Min edit distance (variants)'] = min(self.edit_distances_variants)
            self.data['Max edit distance (variants)'] = max(self.edit_distances_variants)
            self.data['Average edit distance (variants)'] = mean(self.edit_distances_variants)

        for value in self.data.values():
            if isinstance(value, str) and value.isnumeric():
                assert int(value) >= 0

    def __str__(self):
        self.compute()
        return super().__str__()

    def as_csv(self):
        self.compute()
        return super().as_csv()
