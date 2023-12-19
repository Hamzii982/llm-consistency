from src.fixes.Fix import Fix
from src.fixes.Keyword import Keyword


class Move(Fix):

    def __init__(self, lineno: int, text: str, stmt1: str, keyword: Keyword, stmt2: str):
        super().__init__(lineno, text)
        self.stmt1 = stmt1
        self.keyword = keyword
        self.stmt2 = stmt2

    def invalid_change(self, changed_line: str) -> bool:
        pass

    def missing_statement(self) -> str:
        pass

    def apply_fix(self, changed_line: str) -> str:
        pass
