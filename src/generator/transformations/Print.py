from _ast import AST

from src.generator.transformations.AdditionalStatement import AdditionalStatement


class Print(AdditionalStatement):

    def __init__(self, stmt: str, lineno: int, colno: int, program_ast: AST | None = None):
        super().__init__(stmt, lineno, colno, program_ast)
