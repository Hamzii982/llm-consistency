import ast
from abc import abstractmethod

from src.fixes.Fix import Fix
from src.fixes.InvalidFixError import InvalidFixError
from src.fixes.executable.Program import Program
from src.fixes.executable.ProgramLine import ProgramLine


class ExecutableFix(Fix):

    def __init__(self, lineno: int, text: str, explanation: str):
        super().__init__(lineno, text)
        if explanation.endswith('.'):
            self.explanation = explanation[:-1]
        self.explanation = explanation

    def apply_to_program(self, program: Program):
        changed_line_number = self.lineno - 1  # line numbers start at 1 but Python arrays are indexed from 0

        program_lines = program.program_lines
        number_of_lines = len(program_lines)
        if changed_line_number >= number_of_lines:
            raise InvalidFixError('the program has only ' + str(number_of_lines) + ' lines')

        changed_line = program_lines[changed_line_number]

        if self.invalid_change(changed_line):
            raise InvalidFixError(self.missing_statement() + ' does not exist in line ' + str(self.lineno))

        self.apply_fix(changed_line)

        try:
            ast.parse(str(program))  # check if the modified program is syntactically correct
        except (IndentationError, SyntaxError) as e:
            raise InvalidFixError(e.msg)

    def __eq__(self, other):
        if not super().__eq__(other):
            return False
        return self.explanation == other.explanation

    def __str__(self):
        return super().__str__() + ' because ' + self.explanation

    @abstractmethod
    def invalid_change(self, changed_line: ProgramLine) -> bool:
        pass

    @abstractmethod
    def missing_statement(self) -> str:
        pass

    @abstractmethod
    def apply_fix(self, changed_line: ProgramLine):
        pass
