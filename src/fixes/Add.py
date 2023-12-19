import ast

from src.fixes.Fix import Fix
from src.fixes.InvalidFixError import InvalidFixError
from src.fixes.Keyword import Keyword


class Add(Fix):

    def __init__(self, lineno: int, text: str, stmt1: str, keyword: Keyword, stmt2: str):
        super().__init__(lineno, text)
        self.stmt1 = stmt1
        self.keyword = keyword
        self.stmt2 = stmt2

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

        if self.stmt2 not in changed_line:
            raise InvalidFixError(self.stmt2 + ' does not exist in line ' + str(changed_line_number))

        # TODO: apply the change
        changed_program = before + changed_line + after

        try:
            ast.parse(changed_program)  # check if the modified program is syntactically correct
            return changed_program
        except (IndentationError, SyntaxError) as e:
            raise InvalidFixError(e.msg)
