from src.fixes.ExecutableFix import ExecutableFix


class Insert(ExecutableFix):

    def __init__(self, lineno: int, text: str, indentation: str, stmt: str, explanation: str):
        super().__init__(lineno, text, explanation)
        self.indentation = indentation
        self.stmt = stmt

    def invalid_change(self, changed_line: str) -> bool:
        pass

    def missing_statement(self) -> str:
        pass

    def apply_fix(self, changed_line: str) -> str:
        return changed_line
