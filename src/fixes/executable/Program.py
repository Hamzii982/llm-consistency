import ast
from typing import List

from src.fixes.InvalidFixError import InvalidFixError
from src.fixes.executable.ProgramLine import ProgramLine


class Program:

    def __init__(self, program: str):
        self.program_lines: List[ProgramLine] = []
        lines = program.split('\n')
        for number, line in enumerate(lines):
            self.program_lines.append(ProgramLine(number, line))

    def __str__(self):
        remaining_lines = [str(program_line) for program_line in self.program_lines if not program_line.removed]
        return '\n'.join(remaining_lines)

    # after all the fixes have been applied, check if the modified program is syntactically correct
    def check(self):
        try:
            ast.parse(self.__str__())
        except (IndentationError, SyntaxError) as e:
            raise InvalidFixError(e.msg)
