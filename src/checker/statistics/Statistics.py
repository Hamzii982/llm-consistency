import math
from abc import ABC
from statistics import mean, stdev
from typing import Dict, List, Set

from src.checker.statistics.Constants import Consts
from src.checker.statistics.StatisticsType import StatisticsType
from src.runner.Settings import Settings


class Statistics(ABC):

    def __init__(self, settings: Settings, problem: str, program: str):
        self.data: Dict = {Consts.PROB: problem, Consts.PROG: program, Consts.SETTINGS: settings,
                           Consts.LLM: settings.llm_model, Consts.IND: settings.independent_queries,
                           Consts.INC: settings.incremental_prompting, Consts.CHECK_PROG: settings.check_fixed_program,
                           Consts.TESTCASES_PERCENT: settings.percentage_for_validation,
                           Consts.CHECK_FIXES: settings.check_fixes, Consts.ATTEMPTS: settings.max_attempts}
        self.mandatory_keys: List[Consts] = [Consts.PROB, Consts.PROG, Consts.SETTINGS, Consts.CHECK_PROG,
                                             Consts.CHECK_FIXES, Consts.ATTEMPTS]
        self.not_show: List[Consts] = []
        self.sum_keys: List[Consts] = []
        self.mean_keys: List[Consts] = []
        self.already_computed_summary: bool = False
        self.types: Set[StatisticsType] = set()

    def __str__(self) -> str:
        self.compute()
        return ','.join([str(value) for value in self.data.values()])

    def csv_header(self, minimal: bool = False):
        if not minimal:
            return [key for key in self.data.keys() if key not in self.not_show]
        return [key for key in self.data.keys() if key in self.mandatory_keys]

    def as_csv(self, minimal: bool = False):
        self.compute()
        if not minimal:
            return self.format_floats([self.data[key] for key in self.data.keys() if key not in self.not_show])
        return self.format_floats([self.data[key] for key in self.data.keys() if key in self.mandatory_keys])

    def compute(self):
        if not self.already_computed_summary:
            for statistics_type in self.types:
                match statistics_type:
                    case StatisticsType.FIXES_CORRECTNESS:
                        correct = self.data[Consts.CORRECT_FIXES]
                        correct_no_tran = self.data[Consts.CORRECT_FIXES_NO_TRANS]
                        generated_fixes = self.data[Consts.GEN_FIXES]
                        self.data[Consts.CORRECT_FIXES_PERCENT] = (correct + correct_no_tran) * 100 / generated_fixes \
                            if generated_fixes > 0 else float('nan')
                        self.data[Consts.CORRECT_FIXES_VARIANTS] = correct
                        self.data[Consts.CORRECT_FIXES_NO_TRANS_VARIANTS] = \
                            correct_no_tran - self.data[Consts.CORRECT_FIXES_NO_TRANS_PROG]
                    case StatisticsType.PROGRAM_CORRECTNESS:
                        correct = self.data[Consts.CORRECT_PROGS]
                        generated_programs = self.data[Consts.GEN_PROGS]
                        incorrect = generated_programs - correct
                        self.data[Consts.CORRECT_PROGS_PERCENT] = correct * 100 / generated_programs if \
                            generated_programs > 0 else float('nan')
                        self.data[Consts.GEN_PROGS_PERCENT] = generated_programs * 100 / self.data[Consts.TESTED_PROGS]
                        self.data[Consts.CORRECT_VARIANTS] = max(0, correct - self.data[Consts.CORRECT_PROG])
                        self.data[Consts.INCORRECT_VARIANTS] = max(0, incorrect - self.data[Consts.INCORRECT_PROG])
                    case StatisticsType.CONSISTENCY:
                        with_trans = self.data[Consts.CONSISTENT_PROG_TRANS]
                        without_trans = self.data[Consts.CONSISTENT_PROG_NO_TRANS]
                        generated_pairs = self.data[Consts.GEN_PAIRS]
                        self.data[Consts.GEN_PAIRS_PERCENT] = generated_pairs * 100 / self.data[Consts.VARIANTS]
                        self.data[Consts.CONSISTENT_PROG] = with_trans + without_trans
                        self.data[Consts.CONSISTENT_PROG_PERCENT] = self.data[Consts.CONSISTENT_PROG] * 100 / \
                            generated_pairs if generated_pairs > 0 else float('nan')
                        self.data[Consts.CONSISTENT_FIXES_PERCENT] = self.data[Consts.CONSISTENT_FIXES] * 100 / \
                            generated_pairs if generated_pairs > 0 else float('nan')
                    case StatisticsType.SIMILARITY:
                        edit_distances_variants = self.not_nan_values(self.data[Consts.DISTANCE_VARIANTS])
                        if not math.isnan(self.data[Consts.DISTANCE_PROG]):
                            all_edit_distances = [self.data[Consts.DISTANCE_PROG]] + edit_distances_variants
                        else:
                            all_edit_distances = edit_distances_variants
                        self.data[Consts.AVERAGE_DISTANCE] = mean(all_edit_distances) if \
                            len(all_edit_distances) > 0 else float('nan')
                        self.data[Consts.ST_DEV_DISTANCE] = stdev(all_edit_distances) if len(all_edit_distances) > 1 \
                            else float('nan')
                        self.data[Consts.ST_DEV_DISTANCE_VARIANTS] = stdev(edit_distances_variants) if \
                            len(edit_distances_variants) > 1 else float('nan')
                        self.data[Consts.AVERAGE_DISTANCE_VARIANTS] = mean(edit_distances_variants) if \
                            len(edit_distances_variants) > 0 else float('nan')

        self.check_non_negative()
        self.check_percentage()

    def check_non_negative(self):
        for value in self.data.values():
            if isinstance(value, int) or isinstance(value, float):
                assert value >= 0.0 or math.isnan(value)

    def check_percentage(self):
        for key in self.data.keys():
            if '[%]' in str(key):
                value = self.data[key]
                assert 0.0 <= value <= 100.0 or math.isnan(value)

    @staticmethod
    def not_nan_values(elements):
        return [x for x in elements if not math.isnan(x)]

    @staticmethod
    def format_floats(elements: List) -> List:
        result = []
        for element in elements:
            if isinstance(element, float):
                element = float("{:.2f}".format(element))
            result.append(element)
        return result

    def add_summary(self, statistics: List['Statistics']):
        for key in self.sum_keys:
            self.data[key] = sum(self.not_nan_values([s.data[key] for s in statistics]))
        for key in self.mean_keys:
            non_nan = self.not_nan_values([s.data[key] for s in statistics])
            self.data[key] = mean(non_nan) if len(non_nan) > 0 else float('nan')
        self.already_computed_summary = True
