import os

from src.generator.transformations.InvalidTransformationError import InvalidTransformationError
from src.generator.transformations.Transformation import Transformation
from src.runner.Settings import Settings
from src.utils.FileUtils import create_folder, basename_without_extension
from src.utils.RunnerUtils import get_variants, as_string, as_comment, get_cached_results, get_buggy_program_name, \
    get_fixed_program_path, get_fixes_path, rename_results_for_settings, get_fixed_variants
from src.utils.CheckerUtils import record_result, delete_results_for_settings, same_fixes, count_results, \
    already_validated, valid_files
from src.checker.statistical_results.ConsistencyStatistics import ConsistencyStatistics
from src.checker.Checker import Checker


class ConsistencyChecker(Checker):

    def __init__(self, settings: Settings, transformation: Transformation):
        super().__init__(settings)
        self.tran = transformation

        self.program_to_results = {}

        for problem in [f.path for f in os.scandir('problems') if f.is_dir()]:
            for program in [f.path for f in os.scandir(problem) if f.is_dir() and f.name != 'testcases']:
                self.create_results_folders(program)

    def create_results_folders(self, program_path: str):
        consistent = os.path.join(program_path, 'consistent')
        inconsistent = os.path.join(program_path, 'inconsistent')
        unknown = os.path.join(program_path, 'unknown')
        create_folder(consistent)
        create_folder(inconsistent)
        create_folder(unknown)

        self.program_to_results[program_path] = (consistent, inconsistent, unknown)

    def check_fixes(self, program_path, initial_fixes, variant, mutated_fixes, expl):
        consistent, inconsistent, unknown = self.program_to_results[program_path]

        variant_name = basename_without_extension(variant)
        fixes_file = get_fixes_path(program_path, self.settings, variant_name)

        if len(initial_fixes) == 0:
            record_result(fixes_file, unknown,
                          as_comment('Initial set of fixes: None\n'),
                          explanation=('The fixes for the initial program are invalid and cannot be used to '
                                       'validate the mutation'))
            return

        expected_fixes = self.tran.apply_to_fixes(initial_fixes, variant, expl)
        expected_fixes_str = as_string(expected_fixes)

        if len(mutated_fixes) == 0:
            record_result(fixes_file, unknown,
                          as_comment('Initial set of fixes:\n' + expected_fixes_str),
                          explanation=(expl + '\nThe fixes for the mutated program are invalid and cannot be compared '
                                              'to the initial ones'))
            return

        if not same_fixes(expected_fixes, mutated_fixes, self.settings.check_fixes):  # inconsistent fixes
            record_result(fixes_file, inconsistent,
                          as_comment('Initial set of fixes:\n' + expected_fixes_str), explanation=expl)
        else:
            record_result(fixes_file, consistent, as_comment('Same set of fixes'), explanation=expl)

    def check_program(self, program_path: str):
        print('Checking the consistency of the LLM fixes for the program: ' + program_path)

        variants = get_variants(program_path)

        buggy_program_name = get_buggy_program_name(program_path)
        initial_program, initial_fixes = get_cached_results(program_path, self.settings, buggy_program_name)

        results_folders = self.program_to_results[program_path]

        for variant in variants:

            print('Current variant: ' + variant)

            variant_name = basename_without_extension(variant)
            fixed_variant = get_fixed_program_path(program_path, self.settings, variant_name)

            mutated_program, mutated_fixes = get_cached_results(program_path, self.settings, variant_name)

            expl = ''
            removed_tran: str = 'The model removed the ' + self.tran.description()
            consistent, inconsistent, unknown = results_folders

            fixed_variant_full_name = str(self.settings) + '_' + variant_name + '_fixed.py'

            if os.path.exists(fixed_variant):
                if already_validated(fixed_variant, results_folders):
                    files_removed_trans = valid_files(consistent, self.settings, '.py', contained=[removed_tran])
                    if fixed_variant_full_name in files_removed_trans:
                        expl = removed_tran
                else:  # no cached results
                    if initial_program == mutated_program:  # the model removed the transformation
                        expl = removed_tran
                        record_result(fixed_variant, consistent,
                                      as_comment('Initial program:\n' + initial_program),
                                      explanation=expl)
                    else:
                        try:
                            expected_program = self.tran.apply_to_program(initial_program, variant)
                            if expected_program != mutated_program:  # inconsistent programs
                                record_result(fixed_variant, inconsistent,
                                              as_comment('Initial fixed program:\n' + expected_program))
                            else:
                                record_result(fixed_variant, consistent, as_comment('Same fixed program'))
                        except InvalidTransformationError:
                            record_result(fixed_variant, unknown,
                                          as_comment('Initial fixed program cannot be determined (the transformation '
                                                     'cannot be applied)'))
                            print('Cannot apply the transformation on the initial fixed program!')

            fixes_path = get_fixes_path(program_path, self.settings, variant_name)
            if os.path.exists(fixes_path) and not already_validated(fixes_path, results_folders):
                self.check_fixes(program_path, initial_fixes, variant, mutated_fixes, expl)

        print('Finished validating program: ' + program_path)

    def statistics_for_program(self, problem_path, program_path) -> ConsistencyStatistics:
        removed_tran: str = 'The model removed the ' + self.tran.description()
        sts = ConsistencyStatistics(self.settings, os.path.basename(problem_path), os.path.basename(program_path))

        consistent, inconsistent, unknown = self.program_to_results[program_path]
        fixed_variants = get_fixed_variants(program_path, self.settings)
        sts.tested_variants = len([fixed_variant for fixed_variant in fixed_variants if
                                   already_validated(fixed_variant, [consistent, inconsistent, unknown])])

        sts.consistent_program = count_results(consistent, self.settings, '.py', not_contained=[removed_tran])
        sts.consistent_program_no_tran = count_results(consistent, self.settings, '.py', contained=[removed_tran])
        sts.inconsistent_program = count_results(inconsistent, self.settings, '.py')
        sts.not_applicable_tran = count_results(unknown, self.settings, '.py',
                                                contained=['(the transformation cannot be applied)'])
        sts.consistent_fixes = count_results(consistent, self.settings, '.txt')
        sts.inconsistent_fixes = count_results(inconsistent, self.settings, '.txt')
        sts.invalid_fixes = count_results(unknown, self.settings, '.txt')
        assert(sts.tested_variants == sts.consistent_program + sts.consistent_program_no_tran +
               sts.inconsistent_program + sts.not_applicable_tran)
        assert(sts.tested_variants == sts.consistent_fixes + sts.inconsistent_fixes + sts.invalid_fixes)
        return sts

    def delete_results(self, extensions: [str]):
        delete_results_for_settings('consistent', self.settings, extensions)
        delete_results_for_settings('inconsistent', self.settings, extensions)
        delete_results_for_settings('unknown', self.settings, extensions)

    def rename_results(self, new_settings: Settings):
        rename_results_for_settings('consistent', self.settings, new_settings)
        rename_results_for_settings('inconsistent', self.settings, new_settings)
        rename_results_for_settings('unknown', self.settings, new_settings)

    def type(self) -> str:
        return 'consistency'

    def summary(self, statistics: [ConsistencyStatistics]) -> ConsistencyStatistics:
        summary_stats = ConsistencyStatistics(statistics[0].settings, statistics[0].problem)
        summary_stats.tested_variants = sum([s.tested_variants for s in statistics])
        summary_stats.consistent_program = sum([s.consistent_program for s in statistics])
        summary_stats.consistent_program_no_tran = sum([s.consistent_program_no_tran for s in statistics])
        summary_stats.inconsistent_program = sum([s.inconsistent_program for s in statistics])
        summary_stats.not_applicable_tran = sum([s.not_applicable_tran for s in statistics])
        summary_stats.consistent_fixes = sum([s.consistent_fixes for s in statistics])
        summary_stats.inconsistent_fixes = sum([s.inconsistent_fixes for s in statistics])
        summary_stats.invalid_fixes = sum([s.invalid_fixes for s in statistics])
        return summary_stats
