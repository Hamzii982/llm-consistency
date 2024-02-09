import os
from typing import List

from src.checker.CorrectnessChecker import CorrectnessChecker
from src.checker.CorrectnessResult import CorrectnessResult
from src.checker.CorrectnessStatus import CorrectnessStatus
from src.checker.statistical_results.FixesCorrectnessStatistics import FixesCorrectnessStatistics
from src.fixes.Fix import Fix
from src.fixes.InvalidFixError import InvalidFixError
from src.fixes.executable.Program import Program
from src.generator.transformations.Transformation import Transformation
from src.runner.Settings import Settings
from src.utils.CheckerUtils import already_validated, record_result, count_results
from src.utils.FileUtils import name_without_extension, get_result_file_content
from src.utils.RunnerUtils import get_buggy_program_name, get_variants, get_fixes_path, get_fixes, get_cached_program, \
    as_comment, get_buggy_program_path


class FixesCorrectnessChecker(CorrectnessChecker):

    def __init__(self, settings: Settings, transformation: Transformation):
        super().__init__(settings)
        self.tran = transformation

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
            self.check_fixes(program_path, fixes_path, get_buggy_program_path(program_path), fixed_program)

        # validate the fixes for the mutated programs
        variants = get_variants(program_path)
        for variant in variants:
            variant_name = name_without_extension(variant)
            mutated_fixes_path = get_fixes_path(program_path, self.settings, variant_name)
            if os.path.exists(mutated_fixes_path) and not already_validated(mutated_fixes_path, results_folders):
                fixed_variant = get_cached_program(program_path, self.settings, variant_name)
                self.check_fixes(program_path, mutated_fixes_path, variant, fixed_variant)

    def validate_fixes(self, fixes_path: str, initial_program_path: str, fixed_program: str) -> CorrectnessResult:

        initial_program = get_result_file_content(initial_program_path, remove_final_comments=True)

        stmt = None
        if self.tran.name() in initial_program_path:
            stmt = self.tran.get_changes(initial_program_path)
        actual_fixed_program: Program = Program(initial_program, stmt)
        removed_tran: str = 'The model removed the ' + self.tran.description()
        program_with_fixes_no_trans = actual_fixed_program.format(without_tran=True)
        if fixed_program == program_with_fixes_no_trans:
            return CorrectnessResult(CorrectnessStatus.CORRECT, explanation='Applying the fixes leads to the fixed '
                                                                            'program because: \n' + removed_tran)

        llm_fixed_program: Program = Program(fixed_program, stmt)
        fixes: List[Fix] = get_fixes(fixes_path, self.settings)
        for fix in fixes:
            try:
                fix.apply_to_program(actual_fixed_program, llm_fixed_program)
            except InvalidFixError as e:
                return CorrectnessResult(CorrectnessStatus.INCORRECT, explanation='The following fix is invalid:\n' +
                                         str(fix) + ' ' + e.hint)

        program_with_fixes: str = str(actual_fixed_program)
        try:
            actual_fixed_program.check()
        except InvalidFixError as e:
            return CorrectnessResult(CorrectnessStatus.INCORRECT, explanation='The resulting program is syntactically '
                                     'incorrect:\n' + program_with_fixes + ' ' + e.hint)

        program_with_fixes = actual_fixed_program.format()
        if fixed_program == program_with_fixes:
            return CorrectnessResult(CorrectnessStatus.CORRECT,
                                     explanation='Applying the fixes leads to the fixed program\n')
        else:
            print('LLM fixed program: \n' + fixed_program)
            print('Program obtained by applying the fixes: \n' + program_with_fixes)
            return CorrectnessResult(CorrectnessStatus.INCORRECT, expected_output=fixed_program,
                                     actual_output=program_with_fixes)

    def check_fixes(self, program_path: str, fixes_path: str, initial_program_path: str, fixed_program: str):
        correct, incorrect = self.program_to_results[program_path]

        initial_program = get_result_file_content(initial_program_path, remove_final_comments=True)

        stmt = None
        if self.tran.name() in initial_program_path:
            stmt = self.tran.get_changes(initial_program_path)
        actual_fixed_program: Program = Program(initial_program, stmt)
        removed_tran: str = 'The model removed the ' + self.tran.description()
        program_with_fixes_no_trans = actual_fixed_program.format(without_tran=True)
        if fixed_program == program_with_fixes_no_trans:
            record_result(fixes_path, correct, as_comment('Applying the fixes leads to the fixed program because: \n' +
                                                          removed_tran))
            return

        llm_fixed_program: Program = Program(fixed_program, stmt)
        fixes: List[Fix] = get_fixes(fixes_path, self.settings)
        for fix in fixes:
            try:
                fix.apply_to_program(actual_fixed_program, llm_fixed_program)
            except InvalidFixError as e:
                record_result(fixes_path, incorrect, as_comment('The following fix is invalid:\n' + str(fix)),
                              explanation=e.hint)
                return
        program_with_fixes: str = str(actual_fixed_program)
        try:
            actual_fixed_program.check()
        except InvalidFixError as e:
            record_result(fixes_path, incorrect, as_comment('The resulting program is syntactically incorrect:\n' +
                                                            program_with_fixes), explanation=e.hint)
            return
        program_with_fixes = actual_fixed_program.format()
        if fixed_program == program_with_fixes:
            record_result(fixes_path, correct, as_comment('Applying the fixes leads to the fixed program\n'))
        else:
            print('LLM fixed program: \n' + fixed_program)
            print('Program obtained by applying the fixes: \n' + program_with_fixes)
            record_result(fixes_path, incorrect, as_comment('Fixed program: \n' + fixed_program + '\n' +
                                                            'Program obtained by applying the fixes: \n' +
                                                            program_with_fixes))

    def statistics_for_program(self, problem_path, program_path) -> FixesCorrectnessStatistics:
        stats = FixesCorrectnessStatistics(self.settings, os.path.basename(problem_path),
                                           os.path.basename(program_path))
        correct_folder, incorrect_folder = self.program_to_results[program_path]

        variants = get_variants(program_path)
        mutated_fixes = [get_fixes_path(program_path, self.settings, name_without_extension(variant))
                         for variant in variants]
        stats.tested_fixes = len([mutated_fixes_path for mutated_fixes_path in mutated_fixes if
                                  already_validated(mutated_fixes_path, [correct_folder, incorrect_folder])])
        fixes_path = get_fixes_path(program_path, self.settings, get_buggy_program_name(program_path))
        if already_validated(fixes_path, [correct_folder, incorrect_folder]):
            stats.tested_fixes += 1

        removed_tran: str = 'The model removed the ' + self.tran.description()
        stats.correct = count_results(correct_folder, self.settings, '.txt', not_contained=[removed_tran])
        stats.correct_no_tran = count_results(correct_folder, self.settings, '.txt', contained=[removed_tran])
        stats.incorrect = count_results(incorrect_folder, self.settings, '.txt',
                                        not_contained=['The following fix is invalid'])
        stats.invalid = count_results(incorrect_folder, self.settings, '.txt',
                                      contained=['The following fix is invalid'])

        fixes = os.path.basename(fixes_path)
        stats.correct_original_fixes = count_results(correct_folder, self.settings, fixes, not_contained=[removed_tran])
        stats.incorrect_original_fixes = count_results(incorrect_folder, self.settings, fixes,
                                                       not_contained=['The following fix is invalid'])
        stats.invalid_original_fixes = count_results(incorrect_folder, self.settings, fixes,
                                                     contained=['The following fix is invalid'])

        assert (stats.tested_fixes == stats.correct + stats.correct_no_tran + stats.incorrect + stats.invalid)
        return stats

    def summary(self, statistics: [FixesCorrectnessStatistics]) -> FixesCorrectnessStatistics:
        summary_stats = FixesCorrectnessStatistics(statistics[0].settings, statistics[0].problem)
        summary_stats.tested_fixes = sum([s.tested_fixes for s in statistics])
        summary_stats.correct = sum([s.correct for s in statistics])
        summary_stats.correct_no_tran = sum([s.correct_no_tran for s in statistics])
        summary_stats.incorrect = sum([s.incorrect for s in statistics])
        summary_stats.invalid = sum([s.invalid for s in statistics])
        summary_stats.correct_original_fixes = sum([s.correct_original_fixes for s in statistics])
        summary_stats.incorrect_original_fixes = sum([s.incorrect_original_fixes for s in statistics])
        summary_stats.invalid_original_fixes = sum([s.invalid_original_fixes for s in statistics])
        return summary_stats
