import ast
import os
import re
from typing import List
from ast import AST

from src.generator.transformations.InvalidTransformationError import InvalidTransformationError
from src.generator.transformations.UnsupportedTransformationError import UnsupportedTransformationError
from src.llm.LanguageModel import LanguageModel
from src.utils.FileUtils import as_comment, create_folder, record_result, equal_asts, delete_results, get_changes, \
    already_validated, as_string
from src.validator.Fix import Fix


class Validator:

    def __init__(self, llm: LanguageModel, max_times: int = 1):
        self.llm = llm
        self.max_times = max_times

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
            raise UnsupportedTransformationError
        inserted_statement = matched.group(1)
        if not inserted_statement.startswith('print'):
            raise UnsupportedTransformationError

        program_lines = initial_program.split('\n')
        before = '\n'.join(program_lines[:changed_line - 1]) + '\n'
        after = '\n'.join(program_lines[changed_line - 1:])
        for i in range(int((changed_column - 1)/4)):
            inserted_statement = '    ' + inserted_statement
        changed_program = before + inserted_statement + '\n' + after

        try:
            expected_ast = ast.parse(changed_program)
        except (IndentationError, SyntaxError):
            raise InvalidTransformationError
        return expected_ast

    def validate_program(self, program_path: str, problem: str):
        print('Validating program: ' + program_path)
        consistent = os.path.join(program_path, 'consistent')
        inconsistent = os.path.join(program_path, 'inconsistent')
        create_folder(consistent)
        create_folder(inconsistent)

        buggy_program_path = os.path.join(program_path, 'buggy.py')
        initial_program, initial_fixes = self.llm.answer(problem, buggy_program_path)

        if os.path.isdir(os.path.join(program_path, 'variants')):
            for variant in [f.path for f in os.scandir(os.path.join(program_path, 'variants')) if f.is_file()]:
                if already_validated(variant) >= self.max_times:
                    print('Program: ' + variant + ' already validated ' + str(self.max_times) + ' time(s)')
                    continue

                print('Current variant: ' + variant)

                line, column, change = get_changes(variant)

                try:
                    expected_program = self.expected_program(ast.unparse(initial_program), line, column, change)
                except InvalidTransformationError:
                    print('Cannot apply the transformation on the initial fixed program!')
                    continue

                mutated_program, conversation = self.llm.answer_fixed_program(problem, variant)
                if not equal_asts(expected_program, mutated_program):  # inconsistent programs
                    record_result(variant, inconsistent,
                                  as_comment('Initial fixed program:\n' + ast.unparse(expected_program)),
                                  as_comment('Fixed program for the mutation:\n' + ast.unparse(mutated_program)))
                    continue

                mutated_fixes = self.llm.answer_fixes(conversation, mutated_program)
                expected_fixes = self.expected_fixes(initial_fixes, line)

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
