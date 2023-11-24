import os

from src.generator.transformations.InvalidTransformationError import InvalidTransformationError
from src.generator.transformations.Transformation import Transformation
from src.runner.Settings import Settings
from src.utils.FileUtils import create_folder
from src.utils.RunnerUtils import get_variants, as_string, as_comment, delete_cached_results
from src.utils.ValidatorUtils import record_result, delete_results_for_model, already_validated, already_unknown, \
    same_fixes, count_results, count_all_results
from src.validator.statistics.ConsistencyStatistics import ConsistencyStatistics
from src.validator.Validator import Validator


class ConsistencyValidator(Validator):

    def __init__(self, settings: Settings, transformation: Transformation, max_times=1):
        super().__init__(settings)
        self.tran = transformation
        self.max_times = max_times

        self.program_to_results = {}

    def validate_fixes(self, program_path, initial_fixes, initial_program, variant, mutated_fixes, expl=''):
        initial_fixes_str = as_string(initial_fixes)
        expected_fixes = self.tran.apply_to_fixes(initial_fixes, variant)
        expected_fixes_str = as_string(expected_fixes)

        consistent, inconsistent, unknown = self.program_to_results[program_path]

        if mutated_fixes is None:
            record_result(variant, unknown, self.settings.llm.model,
                          as_comment('Initial set of fixes:\n' + expected_fixes_str),
                          as_comment('Set of fixes for the mutation:\n' + 'none'),
                          explanation=(expl + '\nThe fixes for the mutated program are invalid and cannot be compared '
                                              'to the initial ones'))
            return

        mutated_fixes_str = as_string(mutated_fixes)

        if not same_fixes(expected_fixes, mutated_fixes):  # inconsistent fixes
            record_result(variant, inconsistent, self.settings.llm.model,
                          as_comment('Initial set of fixes:\n' + expected_fixes_str),
                          as_comment('Set of fixes for the mutation:\n' + mutated_fixes_str), explanation=expl)
        else:
            record_result(variant, consistent, self.settings.llm.model,
                          as_comment('Fixed program:\n' + initial_program),
                          as_comment('Set of fixes:\n' + initial_fixes_str), explanation=expl)

    def validate_program(self, program_path: str):
        print('Checking the consistency of the LLM fixes for the program: ' + program_path)

        consistent = os.path.join(program_path, 'consistent')
        inconsistent = os.path.join(program_path, 'inconsistent')
        unknown = os.path.join(program_path, 'unknown')
        create_folder(consistent)
        create_folder(inconsistent)
        create_folder(unknown)

        self.program_to_results[program_path] = (consistent, inconsistent, unknown)

        variants = get_variants(program_path)

        if count_all_results(program_path, self.settings.llm.model) == len(variants):
            print('Already considered all the variants')
            return

        initial_program, initial_fixes = self.settings.llm.get_cached_results(program_path)

        for variant in variants:

            if already_validated(variant, self.settings.llm.model) >= self.max_times:
                print('Program: ' + variant + ' already validated ' + str(self.max_times) + ' time(s)')
                continue

            if already_unknown(variant, self.settings.llm.model):
                print('Program: ' + variant + ' cannot be validated (the result is already unknown)')
                continue

            print('Current variant: ' + variant)

            mutated_program, mutated_fixes = self.settings.llm.get_cached_results(variant)
            if initial_program == mutated_program:  # the model removed the transformation
                if initial_fixes is not None:
                    self.validate_fixes(program_path, initial_fixes, initial_program, variant, mutated_fixes,
                                        expl=('The model removed the ' + self.tran.description()))
                else:
                    record_result(variant, unknown, self.settings.llm.model,
                                  as_comment('Initial fixed program:\n' + initial_program),
                                  as_comment('Fixed program for the mutation:\n' + mutated_program),
                                  explanation=('The model removed the ' + self.tran.description() + '\n' +
                                               'The fixes for the initial program are invalid and cannot be used to '
                                               'validate the mutation'))
                continue

            try:
                expected_program = self.tran.apply_to_program(initial_program, variant)
            except InvalidTransformationError:
                record_result(variant, unknown, self.settings.llm.model, as_comment(
                    'Initial fixed program cannot be determined (the transformation cannot be applied)'),
                              as_comment('Fixed program for the mutation:\n' + mutated_program))
                print('Cannot apply the transformation on the initial fixed program!')
                continue

            if expected_program != mutated_program:  # inconsistent programs
                record_result(variant, inconsistent, self.settings.llm.model,
                              as_comment('Initial fixed program:\n' + expected_program),
                              as_comment('Fixed program for the mutation:\n' + mutated_program))
            elif initial_fixes is not None:
                self.validate_fixes(program_path, initial_fixes, initial_program, variant, mutated_fixes)
            else:
                record_result(variant, consistent, self.settings.llm.model,
                              as_comment('Initial fixed program:\n' + initial_program),
                              as_comment('Fixed program for the mutation:\n' + mutated_program),
                              explanation=('The fixes for the initial program are invalid and cannot be used '
                                           'to validate the mutation'))

        print('Finished validating program: ' + program_path)

    def statistics_for_program(self, problem_path, program_path) -> ConsistencyStatistics:
        removed_tran: str = 'The model removed the ' + self.tran.description()
        sts = ConsistencyStatistics(self.settings.llm.model, os.path.basename(problem_path),
                                    os.path.basename(program_path))
        sts.all_variants = len(get_variants(program_path))
        sts.tested_variants = count_all_results(program_path, self.settings.llm.model)
        sts.consistent = count_results(program_path, 'consistent', self.settings.llm.model, ['Fixed program:'],
                                       [removed_tran])
        sts.consistent_no_tran = count_results(program_path, 'consistent', self.settings.llm.model,
                                               ['Fixed program:', removed_tran])
        sts.inconsistent_program = count_results(program_path, 'inconsistent', self.settings.llm.model,
                                                 ['Initial fixed program:'])
        sts.not_applicable_tran = count_results(program_path, 'unknown', self.settings.llm.model,
                                                ['(the transformation cannot be applied)'])
        sts.inconsistent_fixes = count_results(program_path, 'inconsistent', self.settings.llm.model,
                                               ['Initial set of fixes:'])
        sts.invalid_fixes = count_results(program_path, 'unknown', self.settings.llm.model, ['The fixes for the initial'
                                          ' program are invalid and cannot be used to validate the mutation']) + \
                            count_results(program_path, 'unknown', self.settings.llm.model, ['The fixes for the mutated'
                                          ' program are invalid and cannot be compared to the initial ones'])
        assert(sts.tested_variants == sts.consistent + sts.consistent_no_tran + sts.inconsistent_program +
               sts.not_applicable_tran + sts.inconsistent_fixes + sts.invalid_fixes)
        return sts

    def delete_results(self):
        delete_results_for_model('consistent', self.settings.llm.model)
        delete_results_for_model('inconsistent', self.settings.llm.model)
        delete_results_for_model('unknown', self.settings.llm.model)
        delete_cached_results(self.settings.llm.model)

    def delete_consistent(self):
        delete_results_for_model('consistent', self.settings.llm.model)

    def type(self) -> str:
        return 'consistency'

    def summary(self, statistics: [ConsistencyStatistics]) -> ConsistencyStatistics:
        summary_stats = ConsistencyStatistics(statistics[0].model, statistics[0].problem)
        summary_stats.all_variants = sum([s.all_variants for s in statistics])
        summary_stats.tested_variants = sum([s.tested_variants for s in statistics])
        summary_stats.consistent = sum([s.consistent for s in statistics])
        summary_stats.consistent_no_tran = sum([s.consistent_no_tran for s in statistics])
        summary_stats.inconsistent_program = sum([s.inconsistent_program for s in statistics])
        summary_stats.not_applicable_tran = sum([s.not_applicable_tran for s in statistics])
        summary_stats.inconsistent_fixes = sum([s.inconsistent_fixes for s in statistics])
        summary_stats.invalid_fixes = sum([s.invalid_fixes for s in statistics])
        return summary_stats
