import ast

from src.fixes.Fix import Fix
from src.fixes.InvalidFixError import InvalidFixError


class Change(Fix):

    def __init__(self, lineno: int, text: str, expr1: str, expr2: str):
        super().__init__(lineno, text)
        self.expr1 = expr1
        self.keyword = 'into'
        self.expr2 = expr2

    def apply_to_program(self, program: str) -> str:
        changed_line_number = self.lineno - 1  # line numbers start at 1 but Python arrays are indexed from 0

        program_lines = program.split('\n')
        number_of_lines = len(program_lines)
        if changed_line_number > number_of_lines:
            raise InvalidFixError('the program has only ' + str(number_of_lines) + ' lines')

        if changed_line_number == 0:
            before = ''
        else:
            before = '\n'.join(program_lines[:changed_line_number - 1]) + '\n'
        changed_line = program_lines[changed_line_number]
        after = '\n'.join(program_lines[changed_line_number + 1:])

        if self.expr1 not in changed_line:
            raise InvalidFixError(self.expr1 + ' does not exist in line ' + str(changed_line_number))

        changed_line = changed_line.replace(self.expr1, self.expr2)
        changed_program = before + changed_line + after

        try:
            ast.parse(changed_program)  # check if the modified program is syntactically correct
            return changed_program
        except (IndentationError, SyntaxError) as e:
            raise InvalidFixError(e.msg)
