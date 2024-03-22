from statistics import mean

from src.checker.statistical_results.Constants import Consts
from src.runner.Settings import Settings
from src.checker.statistical_results.Statistics import Statistics


class SimilarityStatistics(Statistics):

    def __init__(self, settings: Settings, problem: str = '', program: str = ''):
        super().__init__(settings, problem, program)
        self.data[Consts.TESTED_PROGS] = 0
        self.data[Consts.DISTANCE_PROG] = -1
        self.edit_distances_variants = []
        self.data[Consts.MIN_VARIANTS] = -1
        self.data[Consts.MAX_VARIANTS] = -1
        self.data[Consts.AVERAGE_VARIANTS] = 0

    def compute(self):
        if len(self.edit_distances_variants) > 0:
            self.data[Consts.MIN_VARIANTS] = min(self.edit_distances_variants)
            self.data[Consts.MAX_VARIANTS] = max(self.edit_distances_variants)
            self.data[Consts.AVERAGE_VARIANTS] = mean(self.edit_distances_variants)

        for value in self.data.values():
            if isinstance(value, str) and value.isnumeric():
                assert int(value) >= 0
