import ast
import os
import shutil

from ast import Name, Store, FunctionDef, ClassDef
from sortedcontainers import SortedSet


def create_folder(path: str):
    if not os.path.exists(path):
        os.makedirs(path)


def record_result(variant: str, folder: str, initial_output: str, variant_output: str):
    shutil.copy(variant, folder)
    variant_file_name: str = os.path.basename(variant)
    with open(os.path.join(folder, variant_file_name), 'a') as moved_variant:
        moved_variant.write('\n\n\n' + initial_output + '\n' + variant_output)


def as_comment(result: str) -> str:
    result_as_comment = ''
    for line in result.split('\n'):
        result_as_comment += '#' + line + '\n'
    return result_as_comment


def get_solution_class(program_ast):
    for node in ast.walk(program_ast):
        if isinstance(node, ClassDef) and node.name == 'Solution':
            return node


def get_local_variables(function_ast) -> SortedSet:
    return SortedSet([node.id for node in ast.walk(function_ast) if isinstance(node, Name) and
                      isinstance(node.ctx, Store)])


def get_functions(root_ast) -> SortedSet[FunctionDef]:
    functions = []
    for node in ast.walk(root_ast):
        if isinstance(node, FunctionDef):
            functions.append(node)
    return SortedSet(functions, key=lambda f: f.name)


def get_function_with_name(root_ast, name: str) -> FunctionDef:
    for a_function in get_functions(root_ast):
        if a_function.name == name:
            return a_function


def get_parameters(function_ast) -> SortedSet[str]:
    parameters = [param.arg for param in function_ast.args.args if param.arg != 'self']
    return SortedSet(parameters)


def delete_variants():
    for problem in [f.path for f in os.scandir('problems') if f.is_dir()]:
        for program in [f.path for f in os.scandir(problem) if f.is_dir()]:
            if 'problem_1_GCD' in problem and 'prog_1' in program:
                continue
            else:
                shutil.rmtree(os.path.join(program, 'variants'))
