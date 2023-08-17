import ast
import os
import shutil

from sortedcontainers import SortedSet


def create_folder(path: str):
    if not os.path.exists(path):
        os.makedirs(path)


def record_result(variant: str, folder: str, initial_output: str, variant_output: str):
    shutil.copy(variant, folder)
    variant_file_name: str = os.path.basename(variant)
    with open(folder + '/' + variant_file_name, 'a') as moved_variant:
        moved_variant.write('\n\n\n' + initial_output + '\n' + variant_output)


def as_comment(result: str) -> str:
    result_as_comment = ''
    for line in result.split('\n'):
        result_as_comment += '#' + line + '\n'
    return result_as_comment


def get_solution_class(program_ast):
    for node in ast.walk(program_ast):
        if isinstance(node, ast.ClassDef) and node.name == 'Solution':
            return node


def get_local_variables(class_ast) -> SortedSet:
    return SortedSet([node.id for node in ast.walk(class_ast) if isinstance(node, ast.Name) and
                      isinstance(node.ctx, ast.Store)])


def get_parameters(class_ast) -> SortedSet:
    parameters = []
    for node in ast.walk(class_ast):
        if isinstance(node, ast.FunctionDef):
            parameters += [param.arg for param in node.args.args if param.arg != 'self']
    return SortedSet(parameters)


def get_all_variables(class_ast) -> SortedSet:
    return get_parameters(class_ast).union(get_local_variables(class_ast))
