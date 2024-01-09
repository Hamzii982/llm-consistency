from src.fixes.executable.ExecutableFix import ExecutableFix


class Create(ExecutableFix):

    def __init__(self, lineno: int, text: str, indentation: str, stmt: str, explanation: str):
        super().__init__(lineno, text, explanation)
        self.indentation = indentation
        self.stmt = stmt

    def invalid_change(self, changed_line: str) -> bool:
        return False

    def missing_statement(self) -> str:
        return ''

    def apply_fix(self, changed_line: str) -> str:
        # insert a new line before the changed line
        new_line: str = self.indentation + self.stmt
        return new_line + '\n' + changed_line
