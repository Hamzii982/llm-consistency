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


def get_local_variables(function_ast) -> SortedSet[Name]:
    return SortedSet([node for node in ast.walk(function_ast) if isinstance(node, Name) and
                      isinstance(node.ctx, Store)], key=lambda node: node.id)


def get_functions(root_ast) -> SortedSet[FunctionDef]:
    functions = []
    for node in ast.walk(root_ast):
        if isinstance(node, FunctionDef):
            functions.append(node)
    return SortedSet(functions, key=lambda f: f.name)


# the returned node and the searched node should be equal in terms of content (but not the same reference)
def get_node(root_ast, searched_node):
    line = searched_node.lineno
    column = searched_node.col_offset
    for node in ast.walk(root_ast):
        if type(node) == type(searched_node) and line == node.lineno and column == searched_node.col_offset:
            return node
    return None  # this statement should not be reached


def get_parameters(function_ast) -> SortedSet[str]:
    parameters = [param.arg for param in function_ast.args.args if param.arg != 'self']
    return SortedSet(parameters)


def delete_variants():
    for problem in [f.path for f in os.scandir('problems') if f.is_dir()]:
        for program in [f.path for f in os.scandir(problem) if f.is_dir()]:
            if 'problem_1_GCD' in problem and 'prog_1' in program:
                continue
            else:
                variants_path = os.path.join(program, 'variants')
                if os.path.exists(variants_path) and os.path.isdir(variants_path):
                    shutil.rmtree(os.path.join(program, 'variants'))
