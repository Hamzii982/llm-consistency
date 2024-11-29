import ast
import os

from ast import Name, Store, FunctionDef, AST, If, For
from typing import List

from sortedcontainers import SortedSet

from src.utils.FileUtils import delete_folder, delete_file, is_empty
from src.utils.ParentTransformer import ParentTransformer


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
def get_node(root_ast: AST, searched_node: AST):
    for node in ast.walk(root_ast):
        if equal_nodes(node, searched_node):
            return node
    return None  # this statement should not be reached


def equal_nodes(node1: AST, node2: AST) -> bool:
    if type(node1) != type(node2):
        return False
    if hasattr(node1, 'lineno') and hasattr(node2, 'lineno') and \
            hasattr(node1, 'col_offset') and hasattr(node2, 'col_offset'):
        if node1.lineno == node2.lineno and node1.col_offset == node2.col_offset:
            return True
        return False
    as_string1 = ast.unparse(node1)
    as_string2 = ast.unparse(node2)
    return as_string1 == as_string2


def get_parameters(function_ast) -> SortedSet[str]:
    parameters = [param.arg for param in function_ast.args.args if param.arg != 'self']
    return SortedSet(parameters)


def get_end_scope(parent) -> int:
    if isinstance(parent, For):
        return parent.end_lineno
    gparent = parent.parent
    if isinstance(gparent, If):
        if parent in gparent.body:
            return gparent.body[-1].end_lineno
        if parent in gparent.orelse:
            return gparent.orelse[-1].end_lineno
    if isinstance(gparent, ast.comprehension):
            return parent.end_lineno
    return gparent.end_lineno


def get_indentation_level(program_ast: AST, node) -> int:
    node_with_parents = get_node(ParentTransformer().visit(program_ast), node)
    parents_if = 0
    level = -1
    while node_with_parents.parent is not None:
        if isinstance(node_with_parents.parent, If) and len(node_with_parents.parent.orelse) > 0:
            parents_if += 1
        level += 1
        node_with_parents = node_with_parents.parent
    if parents_if > 1:  # nested if-else statements have the same indentation level
        return level - parents_if + 1
    return level


def get_line_of_main(program_lines: List[str]) -> int:
    for index, line in enumerate(program_lines):
        if '__name__ == \'__main__\':' in line:
            return index
    return -1


def delete_variants(names: List[str]):
    for problem in [f.path for f in os.scandir('problems') if f.is_dir()]:
        for program in [f.path for f in os.scandir(problem) if f.is_dir() and f.name != 'testcases']:
            variants_path = os.path.join(program, 'variants')
            if os.path.exists(variants_path):
                for name in names:
                    for variant in [f.path for f in os.scandir(variants_path) if f.is_file() and name in f.name]:
                        delete_file(variant)
                if is_empty(variants_path):
                    delete_folder(variants_path)
