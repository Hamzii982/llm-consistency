import os
from typing import List

from src.generator.transformations.InvalidTransformationError import InvalidTransformationError
from src.generator.transformations.Transformation import Transformation
from src.runner.Settings import Settings
from src.utils.FileUtils import create_folder, name_without_extension
from src.utils.RunnerUtils import get_variants, as_string, as_comment, get_cached_results, get_buggy_program_name, \
    get_llm_fixed_program_path, get_fixes_path, get_fixed_variants
from src.utils.CheckerUtils import record_result, same_fixes, count_results, already_validated, get_files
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

    def check_fixes(self, program_path, fixes_path, variant, initial_fixes, mutated_fixes, expl):
        consistent, inconsistent, unknown = self.program_to_results[program_path]

        if len(initial_fixes) == 0:
            record_result(fixes_path, unknown,
                          as_comment('Initial set of fixes: None\n'),
                          explanation=('The fixes for the initial program are invalid and cannot be used to '
                                       'validate the mutation'))
            return

        expected_fixes = self.tran.apply_to_initial_fixes(initial_fixes, variant, expl)
        expected_fixes_str = as_string(expected_fixes)

        actual_fixes = self.tran.apply_to_mutated_fixes(mutated_fixes, variant, expl)

        if len(actual_fixes) == 0:
            record_result(fixes_path, unknown,
                          as_comment('Initial set of fixes:\n' + expected_fixes_str),
                          explanation=(expl + '\nThe fixes for the mutated program are invalid and cannot be compared '
                                              'to the initial ones'))
            return

        if not same_fixes(expected_fixes, actual_fixes):  # inconsistent fixes
            record_result(fixes_path, inconsistent,
                          as_comment('Initial set of fixes:\n' + expected_fixes_str), explanation=expl)
        else:
            record_result(fixes_path, consistent, as_comment('Same set of fixes'), explanation=expl)

    def check_program(self, program_path: str):
        print(str(self.settings) + ': checking the consistency of the LLM fixes for the program: ' + program_path)

        variants = get_variants(program_path)

        buggy_program_name = get_buggy_program_name(program_path)
        initial_program, initial_fixes = get_cached_results(program_path, self.settings, buggy_program_name)

        results_folders = self.program_to_results[program_path]

        for variant in variants:

            print('Current variant: ' + variant)

            variant_name = name_without_extension(variant)
            fixed_variant = get_llm_fixed_program_path(program_path, self.settings, variant_name)

            mutated_program, mutated_fixes = get_cached_results(program_path, self.settings, variant_name)

            expl = ''
            removed_tran: str = 'The model removed the ' + self.tran.description()
            consistent, inconsistent, unknown = results_folders

            fixed_variant_full_name = str(self.settings) + '_' + variant_name + '_fixed.py'

            if os.path.exists(fixed_variant):
                if already_validated(fixed_variant, results_folders):
                    files_removed_trans = get_files(consistent, self.settings, '.py', contained=[removed_tran])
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
                self.check_fixes(program_path, fixes_path, variant, initial_fixes, mutated_fixes, expl)

        print('Finished validating program: ' + program_path)

    def statistics_for_program(self, problem_path, program_path) -> ConsistencyStatistics:
        removed_tran: str = 'The model removed the ' + self.tran.description()
        sts = ConsistencyStatistics(self.settings, os.path.basename(problem_path), os.path.basename(program_path))

        consistent, inconsistent, unknown = self.program_to_results[program_path]
        fixed_variants = get_fixed_variants(program_path, self.settings)
        sts.data['Tested variants'] = len([fixed_variant for fixed_variant in fixed_variants if
                                           already_validated(fixed_variant, [consistent, inconsistent, unknown])])

        with_trans = count_results(consistent, self.settings, '.py', not_contained=[removed_tran])
        without_trans = count_results(consistent, self.settings, '.py', contained=[removed_tran])
        sts.data['Consistent program (with transformation)'] = with_trans
        sts.data['Consistent program (removed transformation)'] = without_trans
        sts.data['Inconsistent program'] = count_results(inconsistent, self.settings, '.py')
        sts.data['Not applicable transformation'] = count_results(unknown, self.settings, '.py',
                                                                  contained=['(the transformation cannot be applied)'])
        sts.data['Consistent fixes'] = count_results(consistent, self.settings, '.txt')
        sts.data['Inconsistent fixes'] = count_results(inconsistent, self.settings, '.txt')
        sts.data['Invalid fixes'] = count_results(unknown, self.settings, '.txt')

        assert(sts.data['Tested variants'] == sts.data['Consistent program (with transformation)'] +
               sts.data['Consistent program (removed transformation)'] +
               sts.data['Inconsistent program'] + sts.data['Not applicable transformation'])
        return sts

    def type(self) -> str:
        return 'consistency'

    @staticmethod
    def add_summary(summary_stats: ConsistencyStatistics, statistics: List[ConsistencyStatistics]):
        summary_stats.data['Tested variants'] = sum([s.data['Tested variants'] for s in statistics])
        summary_stats.data['Consistent program (with transformation)'] = sum([s.data['Consistent program (with '
                                                                             'transformation)'] for s in statistics])
        summary_stats.data['Consistent program (removed transformation)'] = sum([s.data['Consistent program '
                                                                                '(removed transformation)'] for
                                                                                 s in statistics])
        summary_stats.data['Inconsistent program'] = sum([s.data['Inconsistent program'] for s in statistics])
        summary_stats.data['Not applicable transformation'] = sum([s.data['Not applicable transformation'] for
                                                                   s in statistics])
        summary_stats.data['Consistent fixes'] = sum([s.data['Consistent fixes'] for s in statistics])
        summary_stats.data['Inconsistent fixes'] = sum([s.data['Inconsistent fixes'] for s in statistics])
        summary_stats.data['Invalid fixes'] = sum([s.data['Invalid fixes'] for s in statistics])

    def summary(self, statistics: List[ConsistencyStatistics]) -> ConsistencyStatistics:
        summary_stats = ConsistencyStatistics(statistics[0].data['Settings'], statistics[0].data['Problem'])
        self.add_summary(summary_stats, statistics)
        return summary_stats

    def overall_summary(self, statistics: List[ConsistencyStatistics]) -> ConsistencyStatistics:
        summary_stats: ConsistencyStatistics = ConsistencyStatistics(statistics[0].data['Settings'])
        self.add_summary(summary_stats, statistics)
        return summary_stats
