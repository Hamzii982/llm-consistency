import ast
import os
from typing import List, Optional

from src.fixes.InvalidFixError import InvalidFixError
from src.fixes.executable.ProgramLine import ProgramLine
from src.generator.transformations.AdditionalStatement import AdditionalStatement
from src.utils.DriverCode import DriverCode
from src.utils.FileUtils import write_and_format, get_file_content, delete_file


class Program:

    def __init__(self, program: str, additional_stmt: Optional[AdditionalStatement] = None):
        self.program_lines: List[ProgramLine] = []
        lines = program.split('\n')
        test_driver = False
        for number, line in enumerate(lines):
            program_line: ProgramLine = ProgramLine(number, line)
            if str(DriverCode.START) in line:
                test_driver = True
            program_line.test_driver = test_driver
            if str(DriverCode.END) in line:
                test_driver = False
            if additional_stmt is not None:
                if additional_stmt.lineno - 1 == number and additional_stmt.format() == line:
                    program_line.additional_statement = True
            self.program_lines.append(program_line)

    def __str__(self):
        remaining_lines = [str(program_line) for program_line in self.program_lines if not program_line.removed]
        return '\n'.join(remaining_lines)

    def length(self) -> int:
        return len(self.program_lines)

    # after all the fixes have been applied, check if the modified program is syntactically correct
    def check(self):
        try:
            ast.parse(self.__str__())
        except (IndentationError, SyntaxError) as e:
            raise InvalidFixError(e.msg)

    def format(self, without_tran: bool = False) -> str:
        tmp = os.path.join(os.getcwd(), 'tmp.py')

        before_driver = '\n'.join([str(program_line) for program_line in self.program_lines if not program_line.removed
                                   and not program_line.test_driver and not program_line.is_empty() and
                                   (not without_tran or without_tran and not program_line.additional_statement)])
        try:
            write_and_format(tmp, ast.unparse(ast.parse(before_driver)))
            formatted_program = get_file_content(tmp)
            test_driver = '\n'.join(
                [str(program_line) for program_line in self.program_lines if not program_line.removed
                 and program_line.test_driver])
            delete_file(tmp)
            formatted_program += '\n\n' + test_driver + '\n'
            # remove empty lines (that might be non-deterministically introduced by formatting)
            formatted_program = os.linesep.join([s for s in formatted_program.splitlines() if s])
            return formatted_program
        except (IndentationError, SyntaxError):
            return ''
