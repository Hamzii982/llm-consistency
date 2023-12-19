import os
from typing import List

from src.checker.CorrectnessChecker import CorrectnessChecker
from src.checker.statistical_results.FixesCorrectnessStatistics import FixesCorrectnessStatistics
from src.fixes.Fix import Fix
from src.fixes.InvalidFixError import InvalidFixError
from src.runner.Settings import Settings
from src.utils.CheckerUtils import already_validated, record_result
from src.utils.FileUtils import name_without_extension
from src.utils.RunnerUtils import get_buggy_program_name, get_variants, get_fixes_path, get_fixes, get_cached_program, \
    as_comment


class FixesCorrectnessChecker(CorrectnessChecker):

    def __init__(self, settings: Settings):
        super().__init__(settings)

    def type(self) -> str:
        return 'fixes_correctness'

    def check_program(self, program_path: str):
        print('Checking the correctness of the LLM fixes for the buggy program: ' + program_path)

        buggy_program_name = get_buggy_program_name(program_path)
        results_folders = self.program_to_results[program_path]

        # validate the fixes for the original buggy program
        fixes_path = get_fixes_path(program_path, self.settings, buggy_program_name)
        if os.path.exists(fixes_path) and not already_validated(fixes_path, results_folders):
            fixed_program = get_cached_program(program_path, self.settings, buggy_program_name)
            self.check_fixes(program_path, fixes_path, fixed_program)

        # validate the fixes for the mutated programs
        variants = get_variants(program_path)
        for variant in variants:
            mutated_fixes_path = get_fixes_path(program_path, self.settings, variant)
            if os.path.exists(mutated_fixes_path) and not already_validated(mutated_fixes_path, results_folders):
                fixed_variant = get_cached_program(program_path, self.settings, name_without_extension(variant))
                self.check_fixes(program_path, mutated_fixes_path, fixed_variant)

    def check_fixes(self, program_path: str, fixes_path: str, fixes_program: str):
        correct, incorrect = self.program_to_results[program_path]

        fixes: List[Fix] = get_fixes(fixes_path, self.settings)
        for fix in fixes:
            try:
                fixes_program = fix.apply_to_program(fixes_program)
            except InvalidFixError as e:
                record_result(fixes_path, incorrect, as_comment('The following fix is incorrect:\n' + str(fix)),
                              explanation=e.hint)
        record_result(fixes_path, correct, as_comment('All the fixes are correct\n'))

    def statistics_for_program(self, problem_path, program_path) -> FixesCorrectnessStatistics:
        stats = FixesCorrectnessStatistics(self.settings, os.path.basename(problem_path),
                                           os.path.basename(program_path))
        # TODO: implement
        return stats

    def summary(self, statistics: [FixesCorrectnessStatistics]) -> FixesCorrectnessStatistics:
        summary_stats = FixesCorrectnessStatistics(statistics[0].settings, statistics[0].problem)
        summary_stats.tested_fixes = sum([s.tested_fixes for s in statistics])
        summary_stats.correct = sum([s.correct for s in statistics])
        summary_stats.correct_no_tran = sum([s.correct_no_tran for s in statistics])
        summary_stats.incorrect = sum([s.incorrect for s in statistics])
        summary_stats.invalid = sum([s.invalid for s in statistics])
        summary_stats.correct_original_fixes = sum([s.correct_original_fixes for s in statistics])
        summary_stats.correct_no_trans_original_fixes = sum([s.correct_no_trans_original_fixes for s in statistics])
        summary_stats.incorrect_original_fixes = sum([s.incorrect_original_fixes for s in statistics])
        summary_stats.invalid_original_fixes = sum([s.invalid_original_fixes for s in statistics])
        return summary_stats
