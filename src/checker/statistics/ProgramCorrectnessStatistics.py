from src.checker.statistics.Constants import Consts
from src.checker.statistics.StatisticsType import StatisticsType
from src.runner.Settings import Settings
from src.checker.statistics.Statistics import Statistics


class ProgramCorrectnessStatistics(Statistics):

    def __init__(self, settings: Settings, problem: str = '', program: str = ''):
        super().__init__(settings, problem, program)
        self.data[Consts.TESTCASES] = -1
        self.data[Consts.TESTED_PROGS] = -1
        self.data[Consts.CORRECT_PROGS] = -1
        self.data[Consts.CORRECT_PROGS_PERCENT] = -1
        self.data[Consts.GEN_PROGS] = -1
        self.data[Consts.GEN_PROGS_PERCENT] = -1
        self.data[Consts.CORRECT_PROG] = -1
        self.data[Consts.INCORRECT_PROG] = -1
        self.data[Consts.CORRECT_VARIANTS] = -1
        self.data[Consts.INCORRECT_VARIANTS] = -1
        self.mandatory_keys += [Consts.TESTED_PROGS, Consts.GEN_PROGS_PERCENT, Consts.CORRECT_PROGS_PERCENT]
        self.sum_keys += [Consts.TESTED_PROGS, Consts.GEN_PROGS, Consts.TESTCASES, Consts.CORRECT_PROGS,
                          Consts.CORRECT_PROG, Consts.INCORRECT_PROG, Consts.CORRECT_VARIANTS,
                          Consts.INCORRECT_VARIANTS]
        self.mean_keys += [Consts.CORRECT_PROGS_PERCENT, Consts.GEN_PROGS_PERCENT]
        self.types.add(StatisticsType.PROGRAM_CORRECTNESS)
