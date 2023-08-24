import ast
import os
from typing import List

from src.generator.PromptGenerator import PromptGenerator
from src.utils.FileUtils import as_comment, create_folder, record_result, equal_asts, delete_results, get_changed_line
from src.utils.GPTUtils import gpt_answer
from src.validator.Fix import Fix


class Validator:

    def __init__(self, model: str):
        self.model = model
        self.prompt_fixes = PromptGenerator([os.path.join('prompts', 'fixes_intro'),
                                             os.path.join('prompts', 'grammar'),
                                             os.path.join('prompts', 'fixes_instructions')]).get_prompt()

    @staticmethod
    def expected_fixes(fixes: List[Fix], variant_file: str) -> List[Fix]:
        changed_line = get_changed_line(variant_file)
        for fix in fixes:
            if changed_line < fix.lineno:
                fix.lineno += 1
        return fixes

    def validate_program(self, program_path: str, problem: str):
        print('Validating program: ' + program_path)
        consistent = os.path.join(program_path, 'consistent')
        inconsistent = os.path.join(program_path, 'inconsistent')
        create_folder(consistent)
        create_folder(inconsistent)

        buggy_program_path = os.path.join(program_path, 'buggy.py')
        initial_program, initial_fixes = gpt_answer(self.model, problem, buggy_program_path, self.prompt_fixes)

        if os.path.isdir(os.path.join(program_path, 'variants')):
            for variant in [f.path for f in os.scandir(os.path.join(program_path, 'variants')) if f.is_file()]:
                print('Current variant: ' + variant)
                mutated_program, mutated_fixes = gpt_answer(self.model, problem, variant, self.prompt_fixes)
                if not equal_asts(initial_program, mutated_program):  # inconsistent programs
                    record_result(variant, inconsistent,
                                  as_comment('Initial fixed program:\n' + ast.unparse(initial_program)),
                                  as_comment('Fixed program for the mutation:\n' + ast.unparse(mutated_program)))
                    continue
                expected_fixes = self.expected_fixes(initial_fixes, variant)
                if expected_fixes != mutated_fixes:  # inconsistent fixes
                    record_result(variant, inconsistent, as_comment('Initial set of fixes:\n' + initial_fixes),
                                  as_comment('Set of fixes for the mutation:\n' + mutated_fixes))
                else:
                    record_result(variant, consistent, as_comment('Fixed program:\n' + ast.unparse(initial_program)),
                                  as_comment('Set of fixes:\n' + initial_fixes))

        print('Finished validating program: ' + program_path)

    def validate_all(self):
        for problem in [f.path for f in os.scandir('problems') if f.is_dir()]:
            for program in [f.path for f in os.scandir(problem) if f.is_dir()]:
                self.validate_program(program, problem)

    @staticmethod
    def delete_all():
        delete_results()
