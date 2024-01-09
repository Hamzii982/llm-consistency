from src.fixes.executable.ExecutableFix import ExecutableFix
from src.fixes.Keyword import Keyword


class Replace(ExecutableFix):

    def __init__(self, lineno: int, text: str, stmt1: str, stmt2: str, explanation: str):
        super().__init__(lineno, text, explanation)
        self.stmt1 = stmt1
        self.keyword = Keyword.WITH
        self.stmt2 = stmt2

    def invalid_change(self, changed_line: str) -> bool:
        return self.stmt1 not in changed_line

    def missing_statement(self) -> str:
        return self.stmt1

    def apply_fix(self, changed_line: str) -> str:
        return changed_line.replace(self.stmt1, self.stmt2)
