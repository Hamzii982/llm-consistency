import os
from typing import List

from src.checker.CorrectnessChecker import CorrectnessChecker
from src.checker.CorrectnessResult import CorrectnessResult
from src.checker.CorrectnessStatus import CorrectnessStatus
from src.checker.Reference import Reference
from src.checker.statistics.Constants import Consts
from src.checker.statistics.FixesCorrectnessStatistics import FixesCorrectnessStatistics
from src.fixes.Fix import Fix
from src.fixes.InvalidFixError import InvalidFixError
from src.fixes.executable.Program import Program
from src.generator.transformations.Transformation import Transformation
from src.runner.Settings import Settings
from src.utils.CheckerUtils import already_validated, record_result, count_results, no_program, get_testcases
from src.utils.FileUtils import name_without_extension, get_file_content
from src.utils.RunnerUtils import get_buggy_program_name, get_variants, get_fixes_path, get_fixes, get_cached_program, \
    as_comment, get_buggy_program_path, cache_program, get_fixed_program_path


class FixesCorrectnessChecker(CorrectnessChecker):

    def __init__(self, settings: Settings, transformation: Transformation, reference: Reference):
        super().__init__(settings)
        self.tran = transformation
        self.reference = reference

    def type(self) -> str:
        return 'fixes_correctness_' + str(self.reference)

    def reference_folder(self) -> str:
        return str(self.reference)

    def check_program(self, program_path: str):
        print(str(self.settings) + ': checking the correctness of the LLM fixes for the buggy program: ' + program_path
              + ' with respect to ' + str(self.reference))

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

    def validate_fixes_against_program(self, fixes: List[Fix], initial_program_path: str, fixed_program: str) -> \
            CorrectnessResult:

        if no_program(fixed_program):
            return CorrectnessResult(CorrectnessStatus.NO_PROGRAM)

        # remove empty lines (that might be non-deterministically introduced by formatting)
        fixed_program = os.linesep.join([s for s in fixed_program.splitlines() if s])

        initial_program = get_file_content(initial_program_path, remove_final_comments=True)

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
            return CorrectnessResult(CorrectnessStatus.INCORRECT,
                                     explanation='The resulting program is syntactically incorrect:\n' +
                                                 program_with_fixes + ' ' + e.hint)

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

    def validate_fixes_against_test_cases(self, program_path: str, fixes: List[Fix], initial_program_path: str):
        buggy_program_name = get_buggy_program_name(program_path)
        program_with_fixes_path = get_fixed_program_path(program_path, self.settings, buggy_program_name,
                                                         applied_fixes=True)
        results_folders = self.program_to_results[program_path]
        problem_path = os.path.dirname(initial_program_path)
        testcases: List = get_testcases(problem_path)

        if os.path.isfile(program_with_fixes_path):  # already cached
            if not already_validated( program_with_fixes_path, results_folders):
                self.check_file(program_with_fixes_path, program_path, testcases)
            return

        initial_program = get_file_content(initial_program_path, remove_final_comments=True)

        stmt = None
        if self.tran.name() in initial_program_path:
            stmt = self.tran.get_changes(initial_program_path)
        actual_fixed_program: Program = Program(initial_program, stmt)
        error_message: str = ''
        for fix in fixes:
            try:
                fix.apply_to_program(actual_fixed_program)
            except InvalidFixError as e:
                error_message += 'The fix ' + str(fix) + ' is incorrect: ' + e.hint + '\n'

        if error_message != '':
            return CorrectnessResult(CorrectnessStatus.INCORRECT, explanation=error_message)

        program_with_fixes: str = str(actual_fixed_program)
        try:
            actual_fixed_program.check()
        except InvalidFixError as e:
            return CorrectnessResult(CorrectnessStatus.INCORRECT,
                                     explanation='The resulting program is syntactically incorrect:\n' +
                                                 program_with_fixes + ' ' + e.hint)

        program_with_fixes = actual_fixed_program.format()
        cache_program(program_path, program_with_fixes, buggy_program_name, self.settings, applied_fixes=True)
        self.check_file(program_with_fixes_path, program_path, testcases)

    def check_fixes(self, program_path: str, fixes_path: str, initial_program_path: str, fixed_program: str):
        correct, incorrect, no_program_folder = self.program_to_results[program_path]

        fixes, error_message = get_fixes(fixes_path, check_fixes=True)
        if error_message != '':
            record_result(fixes_path, incorrect, as_comment(error_message))
            return

        match self.reference:
            case Reference.LLM_FIXED_PROGRAM:
                result = self.validate_fixes_against_program(fixes, initial_program_path, fixed_program)
                match result.status:
                    case CorrectnessStatus.CORRECT:
                        record_result(fixes_path, correct, as_comment(result.explanation))
                    case CorrectnessStatus.INCORRECT:
                        if result.expected_output == '' and result.actual_output == '':
                            record_result(fixes_path, incorrect, as_comment(result.explanation))
                        else:
                            record_result(fixes_path, incorrect,
                                          as_comment('Fixed program: \n' + result.expected_output + '\n' +
                                                     'Program obtained by applying the fixes: \n' +
                                                     result.actual_output))
                    case CorrectnessStatus.NO_PROGRAM:
                        record_result(fixes_path, no_program_folder,
                                      as_comment('Validation is not applicable, since the LLM '
                                                 'did not generate any program'))

            case Reference.TEST_CASES:
                self.validate_fixes_against_test_cases(program_path, fixes, initial_program_path)

    def statistics_for_program(self, problem_path, program_path) -> FixesCorrectnessStatistics:
        stats: FixesCorrectnessStatistics = FixesCorrectnessStatistics(self.settings, os.path.basename(problem_path),
                                                                       os.path.basename(program_path))
        correct_folder, incorrect_folder, no_program_folder = self.program_to_results[program_path]

        variants = get_variants(program_path)
        mutated_fixes = [get_fixes_path(program_path, self.settings, name_without_extension(variant))
                         for variant in variants]
        tested_fixes = len([mutated_fixes_path for mutated_fixes_path in mutated_fixes if
                            already_validated(mutated_fixes_path,
                                              [correct_folder, incorrect_folder, no_program_folder])])
        stats.data[Consts.TESTED_FIXES] = tested_fixes
        fixes_path = get_fixes_path(program_path, self.settings, get_buggy_program_name(program_path))
        if already_validated(fixes_path, [correct_folder, incorrect_folder, no_program_folder]):
            stats.data[Consts.TESTED_FIXES] += 1

        removed_tran: str = 'The model removed the ' + self.tran.description()
        stats.data[Consts.CORRECT_FIXES] = count_results(correct_folder, self.settings, '.txt',
                                                         not_contained=[removed_tran])
        stats.data[Consts.CORRECT_FIXES_NO_TRANS] = \
            count_results(correct_folder, self.settings, '.txt', contained=[removed_tran])
        incorrect = count_results(incorrect_folder, self.settings, '.txt')
        stats.data[Consts.GEN_FIXES] = stats.data[Consts.TESTED_FIXES] - \
                                       count_results(no_program_folder, self.settings, '.txt')

        fixes = os.path.basename(fixes_path)
        stats.data[Consts.CORRECT_FIXES_PROG] = count_results(correct_folder, self.settings, fixes,
                                                              not_contained=[removed_tran])
        stats.data[Consts.CORRECT_FIXES_NO_TRANS_PROG] = \
            count_results(correct_folder, self.settings, fixes, contained=[removed_tran])
        stats.data[Consts.INCORRECT_FIXES_PROG] = count_results(incorrect_folder, self.settings, fixes)
        stats.data[Consts.INCORRECT_FIXES_VARIANTS] = incorrect - stats.data[Consts.INCORRECT_FIXES_PROG]

        assert (stats.data[Consts.GEN_FIXES] == stats.data[Consts.CORRECT_FIXES] +
                stats.data[Consts.CORRECT_FIXES_NO_TRANS] + incorrect)

        return stats
