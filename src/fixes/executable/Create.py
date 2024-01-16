from src.fixes.executable.ExecutableFix import ExecutableFix
from src.fixes.executable.ProgramLine import ProgramLine


class Create(ExecutableFix):

    def __init__(self, lineno: int, text: str, indentation: str, stmt: str, explanation: str):
        super().__init__(lineno, text, explanation)
        self.indentation = indentation
        self.stmt = stmt

    def invalid_change(self, changed_line: ProgramLine) -> bool:
        return False

    def missing_statement(self) -> str:
        return ''

    def apply_fix(self, changed_line: ProgramLine):
        # insert a new line before the changed line
        new_line: str = self.indentation + self.stmt
        changed_line.content = new_line + '\n' + changed_line.content
        changed_line.removed = False
