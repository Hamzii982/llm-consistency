import ast
import copy
import os

from ast import Call, Name, Load, Expr, FunctionDef
from src.generator.transformations.Transformation import Transformation
from src.utils.FileUtils import get_solution_class, get_parameters, get_functions, get_function_with_name


class InsertPrint(Transformation):

    def insert_print_at_all_locations(self, variants_folder: str, program_ast, a_function: FunctionDef, a_var):
        print_statement: Expr = Expr(value=Call(func=Name(id='print', ctx=Load()),
                                                args=[Name(id=a_var, ctx=Load())], keywords=[]))
        function_name = a_function.name
        variant_file_name = 'buggy_print_' + a_var + '_'
        for index, statement in enumerate(a_function.body):
            program_ast_copy = copy.deepcopy(program_ast)
            function_copy = get_function_with_name(program_ast_copy, function_name)
            function_copy.body.insert(index, print_statement)
            with open(os.path.join(variants_folder, variant_file_name + str(index) + '.py'), 'w') as variant:
                variant.write(ast.unparse(program_ast_copy))

    def apply(self, variants_folder: str, program_path: str):
        program_ast = ast.parse(open(program_path, 'r').read())
        solution_class = get_solution_class(program_ast)
        functions = get_functions(solution_class)  # user-defined methods
        for a_function in functions:
            parameters = get_parameters(a_function)
            for param in parameters:
                self.insert_print_at_all_locations(variants_folder, program_ast, a_function, param)
