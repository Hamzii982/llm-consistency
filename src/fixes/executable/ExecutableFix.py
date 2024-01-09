import ast
from abc import abstractmethod

from src.fixes.Fix import Fix
from src.fixes.InvalidFixError import InvalidFixError


class ExecutableFix(Fix):

    def __init__(self, lineno: int, text: str, explanation: str):
        super().__init__(lineno, text)
        if explanation.endswith('.'):
            self.explanation = explanation[:-1]
        self.explanation = explanation

    def apply_to_program(self, program: str) -> str:
        changed_line_number = self.lineno - 1  # line numbers start at 1 but Python arrays are indexed from 0

        program_lines = program.split('\n')
        number_of_lines = len(program_lines)
        if changed_line_number >= number_of_lines:
            raise InvalidFixError('the program has only ' + str(number_of_lines) + ' lines')

        if changed_line_number == 0:
            before = ''
        else:
            before = '\n'.join(program_lines[:changed_line_number]) + '\n'
        changed_line = program_lines[changed_line_number]
        after = '\n'.join(program_lines[changed_line_number + 1:])

        if self.invalid_change(changed_line):
            raise InvalidFixError(self.missing_statement() + ' does not exist in line ' + str(self.lineno))

        changed_line = self.apply_fix(changed_line)
        changed_program = before + changed_line + after

        try:
            ast.parse(changed_program)  # check if the modified program is syntactically correct
            return changed_program
        except (IndentationError, SyntaxError) as e:
            raise InvalidFixError(e.msg)

    @abstractmethod
    def invalid_change(self, changed_line: str) -> bool:
        pass

    @abstractmethod
    def missing_statement(self) -> str:
        pass

    @abstractmethod
    def apply_fix(self, changed_line: str) -> str:
        pass
