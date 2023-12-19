from src.fixes.Fix import Fix


class Change(Fix):

    def __init__(self, lineno: int, text: str, expr1: str, expr2: str):
        super().__init__(lineno, text)
        self.expr1 = expr1
        self.keyword = 'into'
        self.expr2 = expr2

    def apply_to_program(self, program: str) -> str:
        # TODO: implement
        return program
