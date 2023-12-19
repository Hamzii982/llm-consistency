import ast
from abc import ABC, abstractmethod

from src.fixes.InvalidFixError import InvalidFixError


class Fix(ABC):
    def __init__(self, lineno: int, text: str):
        self.lineno: int = lineno
        self.text: str = text

    def __str__(self):
        return 'Line ' + str(self.lineno) + ': ' + self.text

    def __eq__(self, other):
        if isinstance(other, Fix):
            if self.lineno != other.lineno:
                return False
            return self.text.replace('\"', '') == other.text.replace('\"', '')
        return False

    def __hash__(self):
        return self.lineno.__hash__() + self.text.__hash__()

    def apply_to_program(self, program: str) -> str:
        changed_line_number = self.lineno - 1  # line numbers start at 1 but Python arrays are indexed from 0

        program_lines = program.split('\n')
        number_of_lines = len(program_lines)
        if changed_line_number >= number_of_lines:
            raise InvalidFixError('the program has only ' + str(number_of_lines) + ' lines')

        if changed_line_number == 0:
            before = ''
        else:
            before = '\n'.join(program_lines[:changed_line_number - 1]) + '\n'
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
