import ast

from src.fixes.Fix import Fix
from src.fixes.InvalidFixError import InvalidFixError


class Replace(Fix):

    def __init__(self, lineno: int, text: str, stmt1: str, stmt2: str):
        super().__init__(lineno, text)
        self.stmt1 = stmt1
        self.keyword = 'with'
        self.stmt2 = stmt2

    def apply_to_program(self, program: str) -> str:
        program_lines = program.split('\n')
        number_of_lines = len(program_lines)
        if self.lineno > number_of_lines:
            raise InvalidFixError('the program has only ' + str(number_of_lines) + ' lines')

        before = '\n'.join(program_lines[:self.lineno - 1]) + '\n'
        changed_line = program_lines[self.lineno]
        after = '\n'.join(program_lines[self.lineno:])

        if self.stmt1 not in changed_line:
            raise InvalidFixError(self.stmt1 + ' does not exist in line ' + str(self.lineno))

        changed_line = changed_line.replace(self.stmt1, self.stmt2)

        changed_program = before + changed_line + after

        try:
            ast.parse(changed_program)  # check if the modified program is syntactically correct
            return changed_program
        except (IndentationError, SyntaxError) as e:
            raise InvalidFixError(e.msg)
