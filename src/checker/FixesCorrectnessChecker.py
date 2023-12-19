import os
from typing import List

from src.checker.CorrectnessChecker import CorrectnessChecker
from src.checker.statistical_results.FixesCorrectnessStatistics import FixesCorrectnessStatistics
from src.fixes.Fix import Fix
from src.runner.Settings import Settings
from src.utils.CheckerUtils import already_validated
from src.utils.FileUtils import name_without_extension
from src.utils.RunnerUtils import get_buggy_program_name, get_variants, get_fixes_path, get_fixes, get_cached_program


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
            self.check_fixes(fixes_path, fixed_program)

        # validate the fixes for the mutated programs
        variants = get_variants(program_path)
        for variant in variants:
            mutated_fixes_path = get_fixes_path(program_path, self.settings, variant)
            if os.path.exists(mutated_fixes_path) and not already_validated(mutated_fixes_path, results_folders):
                fixed_variant = get_cached_program(program_path, self.settings, name_without_extension(variant))
                self.check_fixes(mutated_fixes_path, fixed_variant)

    def check_fixes(self, fixes_path: str, program: str):
        fixes: List[Fix] = get_fixes(fixes_path, self.settings)
        for fix in fixes:
            program = fix.apply_to_program(program)

    def statistics_for_program(self, problem_path, program_path) -> FixesCorrectnessStatistics:
        stats = FixesCorrectnessStatistics(self.settings, os.path.basename(problem_path),
                                           os.path.basename(program_path))
        # TODO: implement
        return stats

    def summary(self, statistics: [FixesCorrectnessStatistics]) -> FixesCorrectnessStatistics:
        summary_stats = FixesCorrectnessStatistics(statistics[0].settings, statistics[0].problem)
        # TODO: implement
        return summary_stats
