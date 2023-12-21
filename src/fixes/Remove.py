from src.fixes.Fix import Fix


class Remove(Fix):

    def __init__(self, lineno: int, text: str):
        super().__init__(lineno, text)

    def invalid_change(self, changed_line: str) -> bool:
        return False

    def missing_statement(self) -> str:
        return ''

    def apply_fix(self, changed_line: str) -> str:
        return ''
