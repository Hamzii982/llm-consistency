import os

from src.generator.transformations.InvalidTransformationError import InvalidTransformationError
from src.generator.transformations.Transformation import Transformation
from src.llm.LanguageModel import LanguageModel
from src.utils.FileUtils import as_comment, create_folder, record_result, delete_results, already_validated, \
    as_string, get_cached_results, cache_results, already_considered


class Validator:

    def __init__(self, llm: LanguageModel, transformation: Transformation, max_times=1, max_variants=10):
        self.llm = llm
        self.tran = transformation
        self.max_times = max_times
        self.max_variants = max_variants

    def validate_fixes(self, initial_fixes, initial_program, variant, conversation, mutated_program,
                       consistent, inconsistent):
        mutated_fixes = self.llm.answer_fixes(conversation, mutated_program)
        expected_fixes = self.tran.apply_to_fixes(initial_fixes, variant)

        initial_fixes_str = as_string(initial_fixes)
        mutated_fixes_str = as_string(mutated_fixes)
        if expected_fixes != mutated_fixes:  # inconsistent fixes
            record_result(variant, inconsistent, as_comment('Initial set of fixes:\n' + initial_fixes_str),
                          as_comment('Set of fixes for the mutation:\n' + mutated_fixes_str))
        else:
            record_result(variant, consistent, as_comment('Fixed program:\n' + initial_program),
                          as_comment('Set of fixes:\n' + initial_fixes_str))

    def validate_program(self, program_path: str, problem: str):
        print('Validating program: ' + program_path)
        consistent = os.path.join(program_path, 'consistent')
        inconsistent = os.path.join(program_path, 'inconsistent')
        unknown = os.path.join(program_path, 'unknown')
        create_folder(consistent)
        create_folder(inconsistent)
        create_folder(unknown)

        buggy_program_path = os.path.join(program_path, 'buggy.py')

        initial_program, initial_fixes = get_cached_results(program_path, self.llm.model)
        if initial_program is None and initial_fixes is None:  # there are no cached results
            initial_program, initial_fixes = self.llm.answer(problem, buggy_program_path)
            cache_results(program_path, initial_program, initial_fixes, self.llm.model)

        counter = 0
        if os.path.isdir(os.path.join(program_path, 'variants')):
            for variant in [f.path for f in os.scandir(os.path.join(program_path, 'variants')) if f.is_file()]:

                if counter == self.max_variants:
                    print('Already validated %d variants' % self.max_variants)
                    return

                if already_validated(variant) >= self.max_times:
                    counter += 1
                    print('Program: ' + variant + ' already validated ' + str(self.max_times) + ' time(s)')
                    continue

                if already_considered(variant):
                    print('Program: ' + variant + ' cannot be validated (the transformation cannot be applied on the '
                                                  'initial fixed program ')
                    continue

                print('Current variant: ' + variant)

                mutated_program, conversation = self.llm.answer_fixed_program(problem, variant)
                if initial_program == mutated_program:  # the model removed the transformation
                    counter += 1
                    record_result(variant, consistent,
                                  as_comment('Initial fixed program:\n' + initial_program),
                                  as_comment('Fixed program for the mutation:\n' + mutated_program),
                                  explanation=('The model removed the ' + self.tran.description()))
                    self.validate_fixes(initial_fixes, initial_program, variant, conversation, mutated_program,
                                        consistent, inconsistent)
                    continue

                try:
                    expected_program = self.tran.apply_to_program(initial_program, variant)
                except InvalidTransformationError:
                    record_result(variant, unknown, as_comment(
                        'Initial fixed program cannot be determined (the transformation cannot be applied)'),
                                  as_comment('Fixed program for the mutation:\n' + mutated_program))
                    print('Cannot apply the transformation on the initial fixed program!')
                    continue

                counter += 1
                if expected_program != mutated_program:  # inconsistent programs
                    record_result(variant, inconsistent,
                                  as_comment('Initial fixed program:\n' + expected_program),
                                  as_comment('Fixed program for the mutation:\n' + mutated_program))
                else:
                    self.validate_fixes(initial_fixes, initial_program, variant, conversation, mutated_program,
                                        consistent, inconsistent)

        print('Finished validating program: ' + program_path)

    def validate_all(self):
        for problem in [f.path for f in os.scandir('problems') if f.is_dir()]:
            for program in [f.path for f in os.scandir(problem) if f.is_dir()]:
                self.validate_program(program, problem)

    @staticmethod
    def delete_all():
        delete_results()
