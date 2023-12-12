from _ast import AST
from abc import ABC


class ChangedStatement(ABC):

    def __init__(self, stmt: str, lineno: int, colno: int, program_ast: AST | None = None):
        self.stmt = stmt
        self.lineno = lineno
        self.colno = colno
        self.program_ast = program_ast
