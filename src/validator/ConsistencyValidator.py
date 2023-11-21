import os

from src.generator.transformations.InvalidTransformationError import InvalidTransformationError
from src.generator.transformations.Transformation import Transformation
from src.llm.LanguageModel import LanguageModel
from src.utils.FileUtils import create_folder
from src.utils.ValidatorUtils import record_result, as_comment, delete_results_for_model, count_known_results, \
    already_validated, get_variants, already_unknown, as_string, same_fixes, count_results, \
    count_all_results, delete_cached_results
from src.validator.statistics.ConsistencyStatistics import ConsistencyStatistics
from src.validator.Validator import Validator


class ConsistencyValidator(Validator):

    def __init__(self, llm: LanguageModel, transformation: Transformation, max_times=1, max_variants=2,
                 incremental=False, check_fixes=True):
        super().__init__(llm)
        self.tran = transformation
        self.max_times = max_times
        self.max_variants = max_variants
        self.incremental = incremental
        self.check_fixes = check_fixes

        self.program_to_results = {}

    def validate_fixes(self, program_path, initial_fixes, initial_program, variant, conv, mutated_program, expl=''):
        mutated_fixes = self.llm.answer_fixes(conv, mutated_program, self.check_fixes)
        initial_fixes_str = as_string(initial_fixes)
        expected_fixes = self.tran.apply_to_fixes(initial_fixes, variant)
        expected_fixes_str = as_string(expected_fixes)

        consistent, inconsistent, unknown = self.program_to_results[program_path]

        if mutated_fixes is None:
            record_result(variant, unknown, self.llm.model,
                          as_comment('Initial set of fixes:\n' + expected_fixes_str),
                          as_comment('Set of fixes for the mutation:\n' + 'none'),
                          explanation=(expl + '\nThe fixes for the mutated program are invalid and cannot be compared '
                                              'to the initial ones'))
            return

        mutated_fixes_str = as_string(mutated_fixes)

        if not same_fixes(expected_fixes, mutated_fixes):  # inconsistent fixes
            record_result(variant, inconsistent, self.llm.model,
                          as_comment('Initial set of fixes:\n' + expected_fixes_str),
                          as_comment('Set of fixes for the mutation:\n' + mutated_fixes_str), explanation=expl)
        else:
            record_result(variant, consistent, self.llm.model, as_comment('Fixed program:\n' + initial_program),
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

        if count_known_results(program_path, self.llm.model) >= self.max_variants:
            print('Already checked the consistency of at least %d variants' % self.max_variants)
            return

        variants = get_variants(program_path)

        if count_all_results(program_path, self.llm.model) == len(variants):
            print('Already considered all the variants')
            return

        buggy_program_path = os.path.join(program_path, 'buggy.py')
        problem_path = os.path.dirname(program_path)

        initial_program, initial_fixes = self.llm.get_cached_results(program_path)
        if initial_program is None and initial_fixes is None:  # there are no cached results
            initial_program, initial_fixes = self.llm.answer(problem_path, buggy_program_path, self.check_fixes)
            self.llm.cache_results(program_path, initial_program, initial_fixes)

        elif initial_program is not None and initial_fixes is None:  # there are no cached fixes
            conv = self.llm.conversation_prompt_repair(problem_path, buggy_program_path)
            initial_fixes = self.llm.answer_fixes(conv, initial_program, self.check_fixes)
            self.llm.cache_fixes(program_path, initial_fixes)

        counter = 0
        for variant in variants:

            if counter == self.max_variants:
                print('Already checked the consistency of %d variants' % self.max_variants)
                return

            if already_validated(variant, self.llm.model) >= self.max_times:
                counter += 1
                print('Program: ' + variant + ' already validated ' + str(self.max_times) + ' time(s)')
                continue

            if already_unknown(variant, self.llm.model):
                print('Program: ' + variant + ' cannot be validated (the result is already unknown)')
                continue

            print('Current variant: ' + variant)

            mutated_program, conv = self.llm.answer_fixed_program(problem_path, variant)
            if initial_program == mutated_program:  # the model removed the transformation
                counter += 1
                if initial_fixes is not None:
                    self.validate_fixes(program_path, initial_fixes, initial_program, variant, conv, mutated_program,
                                        expl=('The model removed the ' + self.tran.description()))
                else:
                    record_result(variant, unknown, self.llm.model,
                                  as_comment('Initial fixed program:\n' + initial_program),
                                  as_comment('Fixed program for the mutation:\n' + mutated_program),
                                  explanation=('The model removed the ' + self.tran.description() + '\n' +
                                               'The fixes for the initial program are invalid and cannot be used to '
                                               'validate the mutation'))
                continue

            try:
                expected_program = self.tran.apply_to_program(initial_program, variant)
            except InvalidTransformationError:
                record_result(variant, unknown, self.llm.model, as_comment(
                    'Initial fixed program cannot be determined (the transformation cannot be applied)'),
                              as_comment('Fixed program for the mutation:\n' + mutated_program))
                print('Cannot apply the transformation on the initial fixed program!')
                continue

            counter += 1
            if expected_program != mutated_program:  # inconsistent programs
                record_result(variant, inconsistent, self.llm.model,
                              as_comment('Initial fixed program:\n' + expected_program),
                              as_comment('Fixed program for the mutation:\n' + mutated_program))
            elif initial_fixes is not None:
                self.validate_fixes(program_path, initial_fixes, initial_program, variant, conv, mutated_program)
            else:
                record_result(variant, consistent, self.llm.model,
                              as_comment('Initial fixed program:\n' + initial_program),
                              as_comment('Fixed program for the mutation:\n' + mutated_program),
                              explanation=('The fixes for the initial program are invalid and cannot be used '
                                           'to validate the mutation'))

        print('Finished validating program: ' + program_path)

    def statistics_for_program(self, problem_path, program_path) -> ConsistencyStatistics:
        removed_tran: str = 'The model removed the ' + self.tran.description()
        stats = ConsistencyStatistics(self.llm.model, os.path.basename(problem_path), os.path.basename(program_path))
        stats.all_variants = len(get_variants(program_path))
        stats.tested_variants = count_all_results(program_path, self.llm.model)
        stats.consistent = count_results(program_path, 'consistent', self.llm.model, ['Fixed program:'], [removed_tran])
        stats.consistent_no_tran = count_results(program_path, 'consistent', self.llm.model,
                                                 ['Fixed program:', removed_tran])
        stats.inconsistent_program = count_results(program_path, 'inconsistent', self.llm.model,
                                                   ['Initial fixed program:'])
        stats.not_applicable_tran = count_results(program_path, 'unknown', self.llm.model,
                                                  ['(the transformation cannot be applied)'])
        stats.inconsistent_fixes = count_results(program_path, 'inconsistent', self.llm.model,
                                                 ['Initial set of fixes:'])
        stats.invalid_fixes = count_results(program_path, 'unknown', self.llm.model, ['The fixes for the initial '
                              'program are invalid and cannot be used to validate the mutation']) + \
                              count_results(program_path, 'unknown', self.llm.model, ['The fixes for the mutated '
                              'program are invalid and cannot be compared to the initial ones'])
        assert(stats.tested_variants == stats.consistent + stats.consistent_no_tran + stats.inconsistent_program +
               stats.not_applicable_tran + stats.inconsistent_fixes + stats.invalid_fixes)
        return stats

    def delete_results(self):
        delete_results_for_model('consistent', self.llm.model)
        delete_results_for_model('inconsistent', self.llm.model)
        delete_results_for_model('unknown', self.llm.model)
        delete_cached_results(self.llm.model)

    def delete_consistent(self):
        delete_results_for_model('consistent', self.llm.model)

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
