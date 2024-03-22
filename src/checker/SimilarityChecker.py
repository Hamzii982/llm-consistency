import os
import shutil
from statistics import mean
from typing import List

from Levenshtein import distance

from src.checker.statistical_results.Constants import Consts
from src.generator.transformations.InvalidTransformationError import InvalidTransformationError
from src.generator.transformations.Transformation import Transformation
from src.runner.Settings import Settings
from src.utils.FileUtils import name_without_extension
from src.utils.RunnerUtils import get_llm_fixed_program_path, as_comment, get_buggy_program_name, get_fixed_variants, \
    llm_fixed_program_path, get_variants
from src.utils.CheckerUtils import get_edit_distance, already_validated, get_fixed_program_path
from src.checker.Checker import Checker
from src.checker.statistical_results.SimilarityStatistics import SimilarityStatistics


class SimilarityChecker(Checker):

    def __init__(self, settings: Settings, transformation: Transformation):
        super().__init__(settings)
        self.tran = transformation

    def check_program(self, program_path: str):
        print(str(self.settings) + ': computing the edit distance between the LLM fixed program and the reference '
                                   'one for: ' + program_path)
        manually_fixed_program_path = get_fixed_program_path(program_path)

        with open(manually_fixed_program_path, 'r') as buggy_program_file:
            manually_fixed_program: str = buggy_program_file.read()

            # validate the LLM fixed program
            fixed_program_path = llm_fixed_program_path(program_path, self.settings)
            self.check_file(manually_fixed_program, fixed_program_path)

            # validate the fixed mutated programs
            variants = get_variants(program_path)
            for variant in variants:
                fixed_variant = get_llm_fixed_program_path(program_path, self.settings, name_without_extension(variant))
                try:
                    fixed_program = self.tran.apply_to_program(manually_fixed_program, variant)
                except InvalidTransformationError:
                    fixed_program = manually_fixed_program
                self.check_file(fixed_program, fixed_variant)

    @staticmethod
    def check_file(manually_fixed_program: str, fixed_program_path: str):
        if os.path.exists(fixed_program_path):
            with open(fixed_program_path, 'r+') as fixed_program_file:
                fixed_program: str = fixed_program_file.read()
                if '# Edit distance' not in fixed_program:
                    print('Computing the edit distance for the program: ' + fixed_program_path)
                    index_cached_result = fixed_program.index('# Result cached on:')
                    fixed_program = fixed_program[:index_cached_result]
                    edit_distance = distance(fixed_program, manually_fixed_program)
                    fixed_program_file.write(as_comment('Edit distance: ' + str(edit_distance)))

    def type(self) -> str:
        return 'similarity'

    @staticmethod
    def remove_edit_distance(program_path: str, file_path: str):
        tmp = os.path.join(program_path, 'tmp.py')
        with open(file_path, "r") as input_file:
            lines = input_file.readlines()
        with open(tmp, "w") as output_file:
            for line in lines:
                if not line.startswith('# Edit distance'):
                    output_file.write(line)
        shutil.move(tmp, file_path)

    def delete_results(self):
        for problem in [f.path for f in os.scandir('problems') if f.is_dir()]:
            for program in [f.path for f in os.scandir(problem) if f.is_dir() and f.name != 'testcases']:
                fixed_program_path = llm_fixed_program_path(program, self.settings)
                if os.path.exists(fixed_program_path):
                    self.remove_edit_distance(program, fixed_program_path)

                fixed_variants = get_fixed_variants(program, self.settings)
                for fixed_variant in fixed_variants:
                    if os.path.exists(fixed_variant):
                        self.remove_edit_distance(program, fixed_variant)

    def statistics_for_program(self, problem_path, program_path) -> SimilarityStatistics:
        stats = SimilarityStatistics(self.settings, os.path.basename(problem_path), os.path.basename(program_path))

        cached_folder = os.path.join(program_path, 'cached')
        fixed_variants = get_fixed_variants(program_path, self.settings)
        stats.tested_programs = len([fixed_variant for fixed_variant in fixed_variants if
                                     already_validated(fixed_variant, [cached_folder])])
        buggy_program_name = get_buggy_program_name(program_path)
        fixed_program = get_llm_fixed_program_path(program_path, self.settings, buggy_program_name)
        if already_validated(fixed_program, [cached_folder]):
            stats.tested_programs += 1
            stats.edit_distance_fixed_program = get_edit_distance(fixed_program)

        for fixed_variant in fixed_variants:
            if os.path.exists(fixed_variant):
                stats.edit_distances_variants.append(get_edit_distance(fixed_variant))
        return stats

    @staticmethod
    def add_summary(summary_stats: SimilarityStatistics, statistics: List[SimilarityStatistics]):
        summary_stats.tested_programs = sum([s.data['Tested fixed programs (original program + variants)'] for
                                             s in statistics])
        summary_stats.edit_distance_fixed_program = mean([s.data['Edit distance fixed program'] for s in statistics])
        for s in statistics:
            summary_stats.edit_distances_variants += s.edit_distances_variants

    def summary(self, statistics: List[SimilarityStatistics]) -> SimilarityStatistics:
        summary_stats = SimilarityStatistics(statistics[0].data[Consts.SETTINGS], statistics[0].data[Consts.PROB])
        self.add_summary(summary_stats, statistics)
        return summary_stats

    def overall_summary(self, statistics: List[SimilarityStatistics]) -> SimilarityStatistics:
        summary_stats: SimilarityStatistics = SimilarityStatistics(statistics[0].data[Consts.SETTINGS])
        self.add_summary(summary_stats, statistics)
        return summary_stats
