from src.fixes.executable.ExecutableFix import ExecutableFix
from src.fixes.executable.ProgramLine import ProgramLine


class Remove(ExecutableFix):

    def __init__(self, lineno: int, text: str, explanation: str):
        super().__init__(lineno, text, explanation)

    def invalid_change(self, changed_line: ProgramLine) -> bool:
        return False

    def missing_statement(self) -> str:
        return ''

    def apply_fix(self, changed_line: ProgramLine):
        changed_line.removed = True
