import ast
import os
import re
from typing import List
from ast import AST

from src.generator.PromptGenerator import PromptGenerator
from src.generator.transformations.UnsupportedTransformationException import UnsupportedTransformationException
from src.utils.FileUtils import as_comment, create_folder, record_result, equal_asts, delete_results, get_changes
from src.utils.GPTUtils import gpt_answer
from src.validator.Fix import Fix


class Validator:

    def __init__(self, model: str):
        self.model = model
        self.prompt_fixes = PromptGenerator([os.path.join('prompts', 'fixes_intro'),
                                             os.path.join('prompts', 'grammar'),
                                             os.path.join('prompts', 'fixes_instructions')]).get_prompt()

    @staticmethod
    def expected_fixes(fixes: List[Fix], changed_line: int) -> List[Fix]:
        for fix in fixes:
            if changed_line < fix.lineno:
                fix.lineno += 1
        return fixes

    @staticmethod
    def expected_program(initial_program: str, changed_line: int, changed_column: int, change: str) -> AST:
        matched = re.search(r"inserted (.*)", change)
        if not matched:
            raise UnsupportedTransformationException
        inserted_statement = matched.group(1)
        if not inserted_statement.startswith('print'):
            raise UnsupportedTransformationException

        program_lines = initial_program.split('\n')
        before = '\n'.join(program_lines[:changed_line - 1]) + '\n'
        after = '\n'.join(program_lines[changed_line - 1:])
        for i in range(int((changed_column - 1)/4)):
            inserted_statement = '\t' + inserted_statement
        changed_program = before + inserted_statement + '\n' + after
        return ast.parse(changed_program)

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

                line, column, change = get_changes(variant)
                expected_program = self.expected_program(ast.unparse(initial_program), line, column, change)

                mutated_program, mutated_fixes = gpt_answer(self.model, problem, variant, self.prompt_fixes)
                if not equal_asts(expected_program, mutated_program):  # inconsistent programs
                    record_result(variant, inconsistent,
                                  as_comment('Initial fixed program:\n' + ast.unparse(expected_program)),
                                  as_comment('Fixed program for the mutation:\n' + ast.unparse(mutated_program)))
                    continue

                expected_fixes = self.expected_fixes(initial_fixes, line)
                if expected_fixes != mutated_fixes:  # inconsistent fixes
                    record_result(variant, inconsistent, as_comment('Initial set of fixes:\n' + initial_fixes),
                                  as_comment('Set of fixes for the mutation:\n' + mutated_fixes))
                else:
                    record_result(variant, consistent, as_comment('Fixed program:\n' + ast.unparse(initial_program)),
                                  as_comment('Set of fixes:\n' + initial_fixes))
                exit()

        print('Finished validating program: ' + program_path)

    def validate_all(self):
        for problem in [f.path for f in os.scandir('problems') if f.is_dir()]:
            for program in [f.path for f in os.scandir(problem) if f.is_dir()]:
                self.validate_program(program, problem)

    @staticmethod
    def delete_all():
        delete_results()
