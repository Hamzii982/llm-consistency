import ast

from src.generator.transformations.Transformation import Transformation


class InsertPrint(Transformation):

    def apply(self, program_path: str):
        program_ast = ast.parse(open(program_path, 'r').read())
        print(program_ast)
