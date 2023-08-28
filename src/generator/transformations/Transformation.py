import ast
from _ast import AST
from abc import ABC, abstractmethod

from src.utils.FileUtils import get_line_of_main


class Transformation(ABC):

    @abstractmethod
    def apply(self, variants_folder: str, program_path: str):
        pass

    @staticmethod
    def to_file(path: str, program_ast: AST, mutation: str):
        program_lines = ast.unparse(program_ast).split('\n')
        index_main = get_line_of_main(program_lines)
        before_main = '\n'.join(program_lines[:index_main]) + '\n'
        main = '\n'.join(program_lines[index_main:])

        # the AST parser removes the comments, so we need to add them back
        mutated_program = before_main + '\n' + '# Driver Code Starts\n' + main + '\n# Driver Code Ends\n'
        with open(path, 'w') as variant:
            variant.write(mutated_program)
            variant.write('\n\n# Mutations: \n')
            variant.write(mutation)
