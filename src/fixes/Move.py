from src.fixes.Fix import Fix
from src.fixes.Keyword import Keyword


class Move(Fix):

    def __init__(self, lineno: int, text: str, stmt1: str, keyword: Keyword, stmt2: str):
        super().__init__(lineno, text)
        self.stmt1 = stmt1
        self.keyword = keyword
        self.stmt2 = stmt2

    def apply_to_program(self, program: str) -> str:
        # TODO: implement
        return program
