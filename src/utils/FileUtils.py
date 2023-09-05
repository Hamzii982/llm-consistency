import ast
import os
import re
import shutil
import time

from ast import Name, Store, FunctionDef, ClassDef, AST, If, For
from typing import List

from sortedcontainers import SortedSet

from src.utils.ParentTransformer import ParentTransformer
from src.validator.Fix import Fix


def create_folder(path: str):
    if not os.path.exists(path):
        os.makedirs(path)


def record_result(variant: str, folder: str, initial_output: str, variant_output: str, explanation=''):
    shutil.copy(variant, folder)
    now = time.time_ns() // 1_000_000
    variant_file_name_old = os.path.join(folder, os.path.basename(variant))
    variant_file_name_new: str = os.path.splitext(variant_file_name_old)[0] + '_' + str(now) + '.py'
    os.rename(variant_file_name_old, variant_file_name_new)
    with open(variant_file_name_new, 'a') as moved_variant:
        moved_variant.write('\n\n' + initial_output + '\n' + variant_output)
        if explanation != '':
            moved_variant.write('\n' + as_comment('Reason: ' + explanation))


def as_comment(result: str) -> str:
    result_as_comment = ''
    for line in result.split('\n'):
        result_as_comment += '# ' + line + '\n'
    return result_as_comment


def get_solution_class(program_ast):
    for node in ast.walk(program_ast):
        if isinstance(node, ClassDef) and node.name == 'Solution':
            return node
    # this branch should not be reachable
    return None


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
    return gparent.end_lineno


def delete_folder(folder_path):
    if os.path.exists(folder_path) and os.path.isdir(folder_path):
        shutil.rmtree(folder_path)


def delete_variants():
    for problem in [f.path for f in os.scandir('problems') if f.is_dir()]:
        for program in [f.path for f in os.scandir(problem) if f.is_dir()]:
            variants_path = os.path.join(program, 'variants')
            delete_folder(variants_path)


def delete_consistent_results():
    for problem in [f.path for f in os.scandir('problems') if f.is_dir()]:
        for program in [f.path for f in os.scandir(problem) if f.is_dir()]:
            consistent = os.path.join(program, 'consistent')
            delete_folder(consistent)


def delete_inconsistent_results():
    for problem in [f.path for f in os.scandir('problems') if f.is_dir()]:
        for program in [f.path for f in os.scandir(problem) if f.is_dir()]:
            inconsistent = os.path.join(program, 'inconsistent')
            delete_folder(inconsistent)


def delete_unknown_results():
    for problem in [f.path for f in os.scandir('problems') if f.is_dir()]:
        for program in [f.path for f in os.scandir(problem) if f.is_dir()]:
            unknown = os.path.join(program, 'unknown')
            delete_folder(unknown)


def delete_results():
    delete_consistent_results()
    delete_inconsistent_results()
    delete_unknown_results()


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


def get_number_of_occurrences(file: str, folder: str) -> int:
    file_without_extension = os.path.splitext(os.path.basename(file))[0]
    counter = 0
    if os.path.isdir(folder):
        for a_file in [f.path for f in os.scandir(folder) if f.is_file()]:
            file_name = os.path.basename(a_file)
            file_name = file_name[0:file_name.rfind('_')]
            if file_without_extension == file_name:
                counter += 1
    return counter


def get_fixed_program_path(program_path: str, llm_model: str) -> str:
    return os.path.join(program_path, llm_model + '_' + 'fixed.py')


def get_fixes_path(program_path: str, llm_model: str) -> str:
    return os.path.join(program_path, llm_model + '_' + 'fixes.txt')


def get_cached_results(program_path: str, llm_model: str) -> (str | None, List[Fix] | None):
    fixed_program_path = get_fixed_program_path(program_path, llm_model)
    fixes_path = get_fixes_path(program_path, llm_model)
    fixed_solution_class = None
    fixes = None
    if os.path.isfile(fixed_program_path):
        with open(fixed_program_path, 'r') as cached_program:
            fixed_program = ast.parse(cached_program.read())
            fixed_solution_class = ast.unparse(get_solution_class(fixed_program))
        if os.path.isfile(fixes_path):
            with open(fixes_path, 'r') as cached_fixes:
                fixes = get_fixes(cached_fixes.read())
    return fixed_solution_class, fixes


def cache_results(program_path: str, program: str, fixes: List[Fix], llm_model: str):
    cache_program(program_path, program, llm_model)
    cache_fixes(program_path, fixes, llm_model)


def cache_program(program_path: str, program: str, llm_model: str):
    fixed_program_path = get_fixed_program_path(program_path, llm_model)
    with open(fixed_program_path, 'w') as cached_program:
        cached_program.write(program)
    os.system('black -q ' + fixed_program_path)  # format the cached file


def cache_fixes(program_path: str, fixes: List[Fix], llm_model: str):
    with open(get_fixes_path(program_path, llm_model), 'w') as cached_fixes:
        cached_fixes.write(as_string(fixes))


def already_validated(program_path: str) -> int:
    program_path = program_path.replace('variants/', '')
    consistent = os.path.join(os.path.dirname(program_path), 'consistent')
    inconsistent = os.path.join(os.path.dirname(program_path), 'inconsistent')
    return get_number_of_occurrences(program_path, consistent) + get_number_of_occurrences(program_path, inconsistent)


def already_considered(program_path: str) -> bool:
    program_path = program_path.replace('variants/', '')
    unknown = os.path.join(os.path.dirname(program_path), 'unknown')
    return get_number_of_occurrences(program_path, unknown) > 0


def as_string(fixes: List[Fix]) -> str:
    return '\n'.join([str(fix) for fix in fixes])


def get_fixes(fixes_str: str) -> List[Fix]:
    fixes = []
    for fix in fixes_str.split('\n'):
        matched = re.search(r"Line (\d+):(.*)", fix)
        lineno = int(matched.group(1))
        text = matched.group(2).lstrip()
        fixes.append(Fix(lineno, text))

    return fixes


def same_fixes(fixes1: List[Fix], fixes2: List[Fix]) -> bool:
    if len(fixes1) != len(fixes2):
        return False
    for fix1, fix2 in zip(fixes1, fixes2):
        if fix1 != fix2:
            return False
    return True
