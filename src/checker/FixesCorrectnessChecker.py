import os
from typing import List

from src.checker.CorrectnessChecker import CorrectnessChecker
from src.checker.CorrectnessResult import CorrectnessResult
from src.checker.CorrectnessStatus import CorrectnessStatus
from src.checker.statistical_results.Constants import Consts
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
        print(str(self.settings) + ': checking the correctness of the LLM fixes for the buggy program: ' + program_path)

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

    def validate_fixes(self, fixes: List[Fix], initial_program_path: str, fixed_program: str) -> CorrectnessResult:

        initial_program = get_result_file_content(initial_program_path, remove_final_comments=True)

        stmt = None
        if self.tran.name() in initial_program_path:
            stmt = self.tran.get_changes(initial_program_path)
        actual_fixed_program: Program = Program(initial_program, stmt)
        removed_tran: str = 'The model removed the ' + self.tran.description()
        initial_program_no_trans = actual_fixed_program.format(without_tran=True)
        if fixed_program == initial_program_no_trans:
            return CorrectnessResult(CorrectnessStatus.CORRECT, explanation=removed_tran)

        llm_fixed_program: Program = Program(fixed_program, stmt)
        error_message: str = ''
        for fix in fixes:
            try:
                fix.apply_to_program(actual_fixed_program, llm_fixed_program)
            except InvalidFixError as e:
                error_message += 'The fix ' + str(fix) + ' is incorrect: ' + e.hint + '\n'

        if error_message != '':
            return CorrectnessResult(CorrectnessStatus.INCORRECT, explanation=error_message)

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
        fixed_program_no_trans = actual_fixed_program.format(without_tran=True)
        if fixed_program == fixed_program_no_trans:
            return CorrectnessResult(CorrectnessStatus.CORRECT, explanation='Applying the fixes leads to the fixed '
                                                                            'program because: ' + removed_tran)
        else:
            return CorrectnessResult(CorrectnessStatus.INCORRECT, expected_output=fixed_program,
                                     actual_output=program_with_fixes)

    def check_fixes(self, program_path: str, fixes_path: str, initial_program_path: str, fixed_program: str):
        correct, incorrect = self.program_to_results[program_path]

        fixes, error_message = get_fixes(fixes_path, check_fixes=True)
        if error_message != '':
            record_result(fixes_path, incorrect, as_comment(error_message))
            return

        result: CorrectnessResult = self.validate_fixes(fixes, initial_program_path, fixed_program)
        if result.status is CorrectnessStatus.CORRECT:
            record_result(fixes_path, correct, as_comment(result.explanation))
        elif result.expected_output == '' and result.actual_output == '':
            record_result(fixes_path, incorrect, as_comment(result.explanation))
        else:
            record_result(fixes_path, incorrect, as_comment('Fixed program: \n' + result.expected_output + '\n' +
                                                            'Program obtained by applying the fixes: \n' +
                                                            result.actual_output))

    def statistics_for_program(self, problem_path, program_path) -> FixesCorrectnessStatistics:
        stats: FixesCorrectnessStatistics = FixesCorrectnessStatistics(self.settings, os.path.basename(problem_path),
                                                                       os.path.basename(program_path))
        correct_folder, incorrect_folder = self.program_to_results[program_path]

        variants = get_variants(program_path)
        mutated_fixes = [get_fixes_path(program_path, self.settings, name_without_extension(variant))
                         for variant in variants]
        tested_fixes = len([mutated_fixes_path for mutated_fixes_path in mutated_fixes if
                            already_validated(mutated_fixes_path, [correct_folder, incorrect_folder])])
        stats.data['Tested fixes (program + variants)'] = tested_fixes
        fixes_path = get_fixes_path(program_path, self.settings, get_buggy_program_name(program_path))
        if already_validated(fixes_path, [correct_folder, incorrect_folder]):
            stats.data['Tested fixes (program + variants)'] += 1

        removed_tran: str = 'The model removed the ' + self.tran.description()
        stats.data['Correct fixes (program + variants)'] = count_results(correct_folder, self.settings, '.txt',
                                                                         not_contained=[removed_tran])
        stats.data['Correct fixes (removed trans) (program + variants)'] = \
            count_results(correct_folder, self.settings, '.txt', contained=[removed_tran])
        stats.incorrect = count_results(incorrect_folder, self.settings, '.txt')

        fixes = os.path.basename(fixes_path)
        stats.data['Correct fixes program'] = count_results(correct_folder, self.settings, fixes,
                                                                     not_contained=[removed_tran])
        stats.data['Correct fixes (removed trans) program'] = \
            count_results(correct_folder, self.settings, fixes, contained=[removed_tran])
        stats.data['Incorrect fixes program'] = count_results(incorrect_folder, self.settings, fixes)

        assert (stats.data['Tested fixes (program + variants)'] == 0 or
                (stats.data['Correct fixes program'] + stats.data['Correct fixes (removed trans) program'] +
                 stats.data['Incorrect fixes program'] == 1))
        assert (stats.data['Tested fixes (program + variants)'] ==
                stats.data['Correct fixes (program + variants)'] +
                stats.data['Correct fixes (removed trans) (program + variants)'] + stats.incorrect)
        return stats

    @staticmethod
    def add_summary(summary_stats: FixesCorrectnessStatistics, statistics: List[FixesCorrectnessStatistics]):
        summary_stats.data['Tested fixes (program + variants)'] = \
            sum([s.data['Tested fixes (program + variants)'] for s in statistics])
        summary_stats.data['Correct fixes (program + variants)'] = \
            sum([s.data['Correct fixes (program + variants)'] for s in statistics])
        summary_stats.data['Correct fixes (removed trans) (program + variants)'] = \
            sum([s.data['Correct fixes (removed trans) (program + variants)'] for s in statistics])
        summary_stats.incorrect = sum([s.incorrect for s in statistics])
        summary_stats.data['Correct fixes program'] = sum([s.data['Correct fixes program'] for s in statistics])
        summary_stats.data['Correct fixes (removed trans) program'] = \
            sum([s.data['Correct fixes (removed trans) program'] for s in statistics])
        summary_stats.data['Incorrect fixes program'] = sum([s.data['Incorrect fixes program'] for s in statistics])

    def summary(self, stats: List[FixesCorrectnessStatistics]) -> FixesCorrectnessStatistics:
        summary_stats: FixesCorrectnessStatistics = FixesCorrectnessStatistics(stats[0].data[Consts.SETTINGS],
                                                                               stats[0].data[Consts.PROB])
        self.add_summary(summary_stats, stats)
        return summary_stats

    def overall_summary(self, statistics: List[FixesCorrectnessStatistics]) -> FixesCorrectnessStatistics:
        summary_stats: FixesCorrectnessStatistics = FixesCorrectnessStatistics(statistics[0].data[Consts.SETTINGS])
        self.add_summary(summary_stats, statistics)
        return summary_stats
