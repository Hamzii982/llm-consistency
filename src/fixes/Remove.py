from src.fixes.Fix import Fix


class Remove(Fix):

    def __init__(self, lineno: int, text: str, stmt: str):
        super().__init__(lineno, text)
        self.stmt = stmt

    def invalid_change(self, changed_line: str) -> bool:
        return self.stmt not in changed_line

    def missing_statement(self) -> str:
        return self.stmt

    def apply_fix(self, changed_line: str) -> str:
        changed_line = changed_line.replace(self.stmt, '')
        if changed_line.strip() == '':
            return ''
        return changed_line
