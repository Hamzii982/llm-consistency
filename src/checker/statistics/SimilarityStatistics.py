from statistics import mean
from typing import List

from src.checker.statistics.Constants import Consts
from src.checker.statistics.StatisticsType import StatisticsType
from src.runner.Settings import Settings
from src.checker.statistics.Statistics import Statistics


class SimilarityStatistics(Statistics):

    def __init__(self, settings: Settings, problem: str = '', program: str = ''):
        super().__init__(settings, problem, program)
        self.data[Consts.TESTED_PROGS] = -1
        self.data[Consts.AVERAGE_DISTANCE] = -1
        self.data[Consts.ST_DEV_DISTANCE] = -1
        self.data[Consts.DISTANCE_PROG] = -1
        self.data[Consts.DISTANCE_VARIANTS] = []
        self.data[Consts.ST_DEV_DISTANCE_VARIANTS] = -1
        self.data[Consts.AVERAGE_DISTANCE_VARIANTS] = -1
        self.mandatory_keys += [Consts.TESTED_PROGS, Consts.AVERAGE_DISTANCE, Consts.ST_DEV_DISTANCE]
        self.not_show += [Consts.DISTANCE_VARIANTS]
        self.types.add(StatisticsType.SIMILARITY)

    def add_summary(self, statistics: List['SimilarityStatistics']):
        self.data[Consts.TESTED_PROGS] = sum([s.data[Consts.TESTED_PROGS] for s in statistics])
        self.data[Consts.AVERAGE_DISTANCE] = mean(self.not_nan_values([s.data[Consts.AVERAGE_DISTANCE]
                                                                       for s in statistics]))
        self.data[Consts.ST_DEV_DISTANCE] = mean(self.not_nan_values([s.data[Consts.ST_DEV_DISTANCE]
                                                                      for s in statistics]))
        self.data[Consts.DISTANCE_PROG] = mean(self.not_nan_values([s.data[Consts.DISTANCE_PROG]
                                                                    for s in statistics]))
        self.data[Consts.ST_DEV_DISTANCE_VARIANTS] = mean(self.not_nan_values([s.data[Consts.ST_DEV_DISTANCE_VARIANTS]
                                                                               for s in statistics]))
        self.data[Consts.AVERAGE_DISTANCE_VARIANTS] = mean(self.not_nan_values([s.data[Consts.AVERAGE_DISTANCE_VARIANTS]
                                                                                for s in statistics]))
        self.already_computed_summary = True
