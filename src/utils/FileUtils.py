import ast
import os
import re
import shutil
import time

from ast import Name, Store, FunctionDef, AST, If, For
from typing import List

from sortedcontainers import SortedSet

from src.utils.ParentTransformer import ParentTransformer
from src.validator.Fix import Fix
from src.validator.Statistics import Statistics


def create_folder(path: str):
    if not os.path.exists(path):
        os.makedirs(path)


def record_result(variant: str, folder: str, model: str, initial_output: str, variant_output: str, explanation=''):
    shutil.copy(variant, folder)

    today = time.strftime("%d/%m/%Y - %H:%M:%S", time.gmtime())

    now = time.time_ns() // 1_000_000
    variant_file_name_old = os.path.join(folder, os.path.basename(variant))
    variant_file_name_new: str = os.path.splitext(variant_file_name_old)[0] + '_' + model + '_' + str(now) + '.py'
    os.rename(variant_file_name_old, variant_file_name_new)
    with open(variant_file_name_new, 'a') as moved_variant:
        moved_variant.write('\n' + as_comment('Experiment performed on: ' + today + ' GMT'))
        moved_variant.write('\n' + initial_output + '\n' + variant_output)
        if explanation != '':
            moved_variant.write('\n' + as_comment('Reason: ' + explanation))


def as_comment(result: str) -> str:
    result_as_comment = ''
    for line in result.split('\n'):
        result_as_comment += '# ' + line + '\n'
    return result_as_comment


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


def delete_file(file_path):
    if os.path.exists(file_path) and os.path.isfile(file_path):
        os.remove(file_path)


def delete_variants():
    for problem in [f.path for f in os.scandir('problems') if f.is_dir()]:
        for program in [f.path for f in os.scandir(problem) if f.is_dir()]:
            variants_path = os.path.join(program, 'variants')
            delete_folder(variants_path)


def files_for_model(folder, model: str) -> List:
    return [f.path for f in os.scandir(folder) if f.is_file() and model in f.name]


def delete_results_for_model(folder_name: str, model: str):
    for problem in [f.path for f in os.scandir('problems') if f.is_dir()]:
        for program in [f.path for f in os.scandir(problem) if f.is_dir()]:
            folder = os.path.join(program, folder_name)
            if os.path.isdir(folder):
                for file in files_for_model(folder, model):
                    delete_file(file)
                if len(os.listdir(folder)) == 0:
                    delete_folder(folder)


def delete_cached_results(model: str):
    for problem in [f.path for f in os.scandir('problems') if f.is_dir()]:
        for program in [f.path for f in os.scandir(problem) if f.is_dir()]:
            delete_file(get_fixed_program_path(program, model))
            delete_file(get_fixes_path(program, model))


def delete_results(model: str):
    delete_results_for_model('consistent', model)
    delete_results_for_model('inconsistent', model)
    delete_results_for_model('unknown', model)
    delete_cached_results(model)


def count_results_for_model(program: str, folder_name: str, model: str) -> int:
    folder = os.path.join(program, folder_name)
    if os.path.isdir(folder):
        return len(files_for_model(folder, model))
    return 0


def count_results(program: str, model: str) -> int:
    return count_results_for_model(program, 'consistent', model) + \
           count_results_for_model(program, 'inconsistent', model)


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


def get_frequency(file: str, folder: str, model: str) -> int:
    file_without_extension = os.path.splitext(os.path.basename(file))[0]
    counter = 0
    if os.path.isdir(folder):
        for a_file in [f.path for f in os.scandir(folder) if f.is_file()]:
            file_name = os.path.basename(a_file)
            file_name = file_name[0:file_name.rfind('_')]
            if file_without_extension + '_' + model == file_name:
                counter += 1
    return counter


def get_variants(program_path: str):
    if os.path.isdir(os.path.join(program_path, 'variants')):
        return [f.path for f in os.scandir(os.path.join(program_path, 'variants')) if f.is_file()]
    return []


def already_validated(program_path: str, model: str) -> int:
    program_path = program_path.replace('variants/', '')
    consistent = os.path.join(os.path.dirname(program_path), 'consistent')
    inconsistent = os.path.join(os.path.dirname(program_path), 'inconsistent')
    return get_frequency(program_path, consistent, model) + get_frequency(program_path, inconsistent, model)


def already_considered(program_path: str, model: str) -> bool:
    program_path = program_path.replace('variants/', '')
    unknown = os.path.join(os.path.dirname(program_path), 'unknown')
    return get_frequency(program_path, unknown, model) > 0


def as_string(fixes: List[Fix]) -> str:
    return '\n'.join([str(fix) for fix in fixes])


def get_fixed_program_path(program_path: str, model: str) -> str:
    return os.path.join(program_path, model + '_' + 'fixed.py')


def get_fixes_path(program_path: str, model: str) -> str:
    return os.path.join(program_path, model + '_' + 'fixes.txt')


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


def summary(statistics: [Statistics]) -> Statistics:
    summary_stats = Statistics(statistics[0].model, statistics[0].problem)
    summary_stats.all_variants = sum([s.all_variants for s in statistics])
    summary_stats.tested_variants = sum([s.tested_variants for s in statistics])
    summary_stats.both_consistent = sum([s.both_consistent for s in statistics])
    summary_stats.inconsistent_program = sum([s.inconsistent_program for s in statistics])
    summary_stats.inconsistent_fixes = sum([s.inconsistent_fixes for s in statistics])
    return summary_stats
