from src.fixes.ExecutableFix import ExecutableFix
from src.fixes.Keyword import Keyword


class Change(ExecutableFix):

    def __init__(self, lineno: int, text: str, expr1: str, expr2: str, explanation: str):
        super().__init__(lineno, text, explanation)
        self.expr1 = expr1
        self.keyword = Keyword.INTO
        self.expr2 = expr2

    def invalid_change(self, changed_line: str) -> bool:
        return self.expr1 not in changed_line

    def missing_statement(self) -> str:
        return self.expr1

    def apply_fix(self, changed_line: str) -> str:
        return changed_line.replace(self.expr1, self.expr2)
