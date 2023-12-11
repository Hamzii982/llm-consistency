from _ast import AST


class Print:

    def __init__(self, program_ast: AST, stmt: str, lineno: int, colno: int):
        self.program_ast = program_ast
        self.stmt = stmt
        self.lineno = lineno
        self.colno = colno
