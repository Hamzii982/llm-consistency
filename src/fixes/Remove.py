from src.fixes.Fix import Fix


class Remove(Fix):

    def __init__(self, lineno: int, text: str, stmt: str):
        super().__init__(lineno, text)
        self.stmt = stmt

    def apply_to_program(self, program: str) -> str:
        # TODO: implement
        return program
