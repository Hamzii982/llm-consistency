import os
from statistics import mean

from Levenshtein import distance

from src.runner.Settings import Settings
from src.utils.FileUtils import basename_without_extension
from src.utils.RunnerUtils import get_fixed_program_path, as_comment, get_buggy_program_path, get_variants
from src.utils.ValidatorUtils import get_edit_distance
from src.validator.Validator import Validator
from src.validator.statistical_results.SimilarityStatistics import SimilarityStatistics


class SimilarityValidator(Validator):

    def __init__(self, settings: Settings):
        super().__init__(settings)

    def validate_program(self, program_path: str):
        print('Checking the edit distance of the LLM fixes for the program: ' + program_path)

        # validate the fixed program
        buggy_program_path = get_buggy_program_path(program_path)
        self.validate_file(program_path, self.settings, buggy_program_path)

        # validate the fixed mutated programs
        variants = get_variants(program_path)
        for variant in variants:
            self.validate_file(program_path, self.settings, variant)

    @staticmethod
    def validate_file(program_path, settings, buggy_program_path):
        fixed_program_path = get_fixed_program_path(program_path, settings,
                                                    basename_without_extension(buggy_program_path))
        with open(buggy_program_path, 'r') as buggy_program_file:
            buggy_program: str = buggy_program_file.read()
            if '# Mutations:' in buggy_program:
                buggy_program = buggy_program[:buggy_program.index('# Mutations:')]
            with open(fixed_program_path, 'r+') as fixed_program_file:
                fixed_program: str = fixed_program_file.read()
                if '# Edit distance' not in fixed_program:
                    print('Computing the edit distance for the program: ' + fixed_program_path)
                    index_cached_result = fixed_program.index('# Result cached on:')
                    fixed_program = fixed_program[:index_cached_result]
                    edit_distance = distance(fixed_program, buggy_program)
                    fixed_program_file.write(as_comment('Edit distance: ' + str(edit_distance)))

    def type(self) -> str:
        return 'similarity'

    def statistics_for_program(self, problem_path, program_path) -> SimilarityStatistics:
        stats = SimilarityStatistics(self.settings, os.path.basename(problem_path), os.path.basename(program_path))
        stats.tested_programs = 1
        buggy_program_path = get_buggy_program_path(program_path)
        buggy_program_name = basename_without_extension(buggy_program_path)
        fixed_program = get_fixed_program_path(program_path, self.settings, buggy_program_name)
        stats.edit_distances.append(get_edit_distance(fixed_program))
        return stats

    def summary(self, statistics: [SimilarityStatistics]) -> SimilarityStatistics:
        summary_stats = SimilarityStatistics(statistics[0].settings, statistics[0].problem)
        summary_stats.tested_programs = sum([s.tested_programs for s in statistics])
        summary_stats.tested_variants = sum([s.tested_variants for s in statistics])
        summary_stats.edit_distance_fixed_program = mean([s.edit_distance_fixed_program for s in statistics])
        for s in statistics:
            summary_stats.edit_distances += s.edit_distances
        return summary_stats
