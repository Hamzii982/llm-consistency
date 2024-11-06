from _ast import AST
from abc import ABC
from typing import Optional


class AdditionalStatement(ABC):

    def __init__(self, stmt: str, lineno: int, colno: int, program_ast: Optional[AST] = None):
        self.stmt = stmt
        self.lineno = lineno
        self.colno = colno
        self.program_ast = program_ast

    def format(self) -> str:
        inserted_statement = self.stmt
        for i in range(int((self.colno - 1) / 4)):
            inserted_statement = '    ' + inserted_statement
        return inserted_statement
