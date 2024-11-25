import ast
import os
from _ast import AST
from abc import ABC, abstractmethod
from typing import List

from src.generator.transformations.AdditionalStatement import AdditionalStatement
from src.utils.DriverCode import DriverCode
from src.utils.GeneratorUtils import get_line_of_main
from src.fixes.Fix import Fix


class Transformation(ABC):

    @abstractmethod
    def name(self) -> str:
        pass

    @abstractmethod
    def description(self) -> str:
        pass

    @abstractmethod
    def apply(self, variants_folder: str, program_path: str):
        pass

    @abstractmethod
    def apply_to_program(self, initial_program: str, variant: str):
        pass

    @abstractmethod
    def apply_to_initial_fixes(self, fixes: List[Fix], variant: str, explanation: str) -> List[Fix]:
        pass

    @abstractmethod
    def apply_to_mutated_fixes(self, fixes: List[Fix], variant: str, explanation: str) -> List[Fix]:
        pass

    def get_changes(self, variant_file: str) -> AdditionalStatement:
        pass

    @staticmethod
    def get_mutation(variant_file: str) -> str:
        with open(variant_file, 'r') as variant:
            content = os.linesep.join([line for line in variant.read().splitlines() if line]).split('\n')
            assert (content[-2] == '# Mutations:')
            return content[-1]

    @staticmethod
    def to_file(path: str, program_ast: AST, mutation: str):
        program_lines = ast.unparse(program_ast).split('\n')
        index_main = get_line_of_main(program_lines)
        if index_main == -1:
            before_main = '\n'.join(program_lines) + '\n'
            main = ''
        else:
            before_main = '\n'.join(program_lines[:index_main]) + '\n'
            main = '\n'.join(program_lines[index_main:])

        # the AST parser removes the comments, so we need to add them back
        mutated_program = before_main + '\n' + str(DriverCode.START) + '\n' + main + '\n' + str(DriverCode.END) + '\n'
        with open(path, 'w') as variant:
            variant.write(mutated_program)
            variant.write('\n\n# Mutations: \n')
            variant.write(mutation)
