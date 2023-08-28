import ast
from _ast import AST
from abc import ABC, abstractmethod


class Transformation(ABC):

    @abstractmethod
    def apply(self, variants_folder: str, program_path: str):
        pass

    @staticmethod
    def write_variant_to_file(path: str, program_ast: AST, mutation: str):
        with open(path, 'w') as variant:
            variant.write(ast.unparse(program_ast))
            variant.write('\n\n# Mutations: \n')
            variant.write(mutation)
