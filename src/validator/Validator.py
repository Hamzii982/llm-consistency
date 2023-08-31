import ast
import os

from src.generator.transformations.InvalidTransformationError import InvalidTransformationError
from src.generator.transformations.Transformation import Transformation
from src.llm.LanguageModel import LanguageModel
from src.utils.FileUtils import as_comment, create_folder, record_result, equal_asts, delete_results, \
    already_validated, as_string, get_cached_results, cache_results


class Validator:

    def __init__(self, llm: LanguageModel, transformation: Transformation, max_times=1, max_variants=5):
        self.llm = llm
        self.tran = transformation
        self.max_times = max_times
        self.max_variants = max_variants

    def validate_program(self, program_path: str, problem: str):
        print('Validating program: ' + program_path)
        consistent = os.path.join(program_path, 'consistent')
        inconsistent = os.path.join(program_path, 'inconsistent')
        create_folder(consistent)
        create_folder(inconsistent)

        buggy_program_path = os.path.join(program_path, 'buggy.py')

        initial_program, initial_fixes = get_cached_results(program_path, self.llm.model)
        if initial_program is None and initial_fixes is None:  # there are no cached results
            initial_program, initial_fixes = self.llm.answer(problem, buggy_program_path)
            cache_results(program_path, initial_program, initial_fixes, self.llm.model)

        counter = 0
        if os.path.isdir(os.path.join(program_path, 'variants')):
            for variant in [f.path for f in os.scandir(os.path.join(program_path, 'variants')) if f.is_file()]:

                if counter == self.max_variants:
                    return

                if already_validated(variant) >= self.max_times:
                    counter += 1
                    print('Program: ' + variant + ' already validated ' + str(self.max_times) + ' time(s)')
                    continue

                print('Current variant: ' + variant)

                try:
                    expected_program = self.tran.apply_to_program(ast.unparse(initial_program), variant)
                except InvalidTransformationError:
                    print('Cannot apply the transformation on the initial fixed program!')
                    continue

                counter += 1
                mutated_program, conversation = self.llm.answer_fixed_program(problem, variant)

                if not equal_asts(expected_program, mutated_program):  # inconsistent programs
                    if equal_asts(initial_program, mutated_program):   # the model removed the transformation
                        record_result(variant, inconsistent,
                                      as_comment('Initial fixed program:\n' + ast.unparse(expected_program)),
                                      as_comment('Fixed program for the mutation:\n' + ast.unparse(mutated_program)),
                                      explanation=as_comment('The model removed the ' + self.tran.description()))
                    else:
                        record_result(variant, inconsistent,
                                      as_comment('Initial fixed program:\n' + ast.unparse(expected_program)),
                                      as_comment('Fixed program for the mutation:\n' + ast.unparse(mutated_program)))
                    continue

                mutated_fixes = self.llm.answer_fixes(conversation, mutated_program)
                expected_fixes = self.tran.apply_to_fixes(initial_fixes, variant)

                initial_fixes_str = as_string(initial_fixes)
                mutated_fixes_str = as_string(mutated_fixes)
                if expected_fixes != mutated_fixes:  # inconsistent fixes
                    record_result(variant, inconsistent, as_comment('Initial set of fixes:\n' + initial_fixes_str),
                                  as_comment('Set of fixes for the mutation:\n' + mutated_fixes_str))
                else:
                    record_result(variant, consistent, as_comment('Fixed program:\n' + ast.unparse(initial_program)),
                                  as_comment('Set of fixes:\n' + initial_fixes_str))

        print('Finished validating program: ' + program_path)

    def validate_all(self):
        for problem in [f.path for f in os.scandir('problems') if f.is_dir()]:
            for program in [f.path for f in os.scandir(problem) if f.is_dir()]:
                self.validate_program(program, problem)

    @staticmethod
    def delete_all():
        delete_results()
