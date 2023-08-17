import ast

from src.generator.transformations.Transformation import Transformation
from src.utils.FileUtils import get_solution_class, get_all_variables


class InsertPrint(Transformation):

    def apply(self, program_path: str):
        program_ast = ast.parse(open(program_path, 'r').read())
        solution_class = get_solution_class(program_ast)
        all_variables = get_all_variables(solution_class)
        print(program_path + '\n')
        print(all_variables)
        print('\n')
