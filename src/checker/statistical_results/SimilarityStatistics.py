from statistics import mean, stdev
from typing import List

from src.checker.statistical_results.Constants import Consts
from src.runner.Settings import Settings
from src.checker.statistical_results.Statistics import Statistics


class SimilarityStatistics(Statistics):

    def __init__(self, settings: Settings, problem: str = '', program: str = ''):
        super().__init__(settings, problem, program)
        self.data[Consts.TESTED_PROGS] = -1
        self.data[Consts.AVERAGE_DISTANCE] = -1
        self.data[Consts.ST_DEV_DISTANCE] = -1
        self.data[Consts.DISTANCE_PROG] = -1
        self.edit_distances_variants = []
        self.data[Consts.ST_DEV_DISTANCE_VARIANTS] = -1
        self.data[Consts.AVERAGE_DISTANCE_VARIANTS] = -1
        self.mandatory_keys += [Consts.TESTED_PROGS, Consts.AVERAGE_DISTANCE, Consts.ST_DEV_DISTANCE]

    def compute(self):
        if not self.already_computed_summary:
            self.data[Consts.AVERAGE_DISTANCE] = mean([self.data[Consts.DISTANCE_PROG]] + self.edit_distances_variants)
            self.data[Consts.ST_DEV_DISTANCE] = stdev([self.data[Consts.DISTANCE_PROG]] + self.edit_distances_variants)
            if len(self.edit_distances_variants) > 0:
                self.data[Consts.ST_DEV_DISTANCE_VARIANTS] = stdev(self.edit_distances_variants)
                self.data[Consts.AVERAGE_DISTANCE_VARIANTS] = mean(self.edit_distances_variants)

        self.check_non_negative()
        self.check_percentage()

    def add_summary(self, statistics: List['SimilarityStatistics']):
        self.data[Consts.TESTED_PROGS] = sum([s.data[Consts.TESTED_PROGS] for s in statistics])
        self.data[Consts.AVERAGE_DISTANCE] = mean([s.data[Consts.AVERAGE_DISTANCE] for s in statistics])
        self.data[Consts.ST_DEV_DISTANCE] = mean([s.data[Consts.ST_DEV_DISTANCE] for s in statistics])
        self.data[Consts.DISTANCE_PROG] = mean([s.data[Consts.DISTANCE_PROG] for s in statistics])
        self.data[Consts.ST_DEV_DISTANCE_VARIANTS] = mean([s.data[Consts.ST_DEV_DISTANCE_VARIANTS] for s in statistics])
        self.data[Consts.AVERAGE_DISTANCE_VARIANTS] = mean([s.data[Consts.AVERAGE_DISTANCE_VARIANTS] for
                                                            s in statistics])

        self.already_computed_summary = True
