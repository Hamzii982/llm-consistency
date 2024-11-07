import os
import re
import shutil
import time
from functools import cmp_to_key
from typing import List, Tuple

from sortedcontainers import SortedSet

from src.checker.Checker import Checker
from src.checker.Reference import Reference
from src.runner.Settings import Settings
from src.fixes.Fix import Fix
from src.utils.FileUtils import get_file_content
from src.utils.RunnerUtils import as_comment


def record_result(file: str, folder: str, expected_output: str, explanation=''):
    shutil.copy(file, folder)

    today = time.strftime("%d/%m/%Y - %H:%M:%S", time.gmtime())

    file_name = os.path.join(folder, os.path.basename(file))
    with open(file_name, 'a') as updated_file:
        updated_file.write('\n' + as_comment('Experiment performed on: ' + today + ' GMT'))
        updated_file.write('\n' + expected_output)
        if explanation != '':
            updated_file.write('\n' + as_comment('Reason: ' + explanation))


def get_master_solution_path(program_path: str) -> str:
    return os.path.join(program_path, 'fixed.py')


def get_edit_distance(file_path: str, reference: Reference) -> float:
    with open(file_path, 'r') as current_file:
        current_program: str = current_file.read()
        edit_regex = r'# Edit distance to ' + str(reference) + ': (nan|\d+)'
        matched = re.search(edit_regex, current_program)
        return float(matched.group(1))


def already_validated(file_path: str, folders) -> bool:
    file_name = os.path.basename(file_path)
    for folder in folders:
        if os.path.exists(folder) and file_name in os.listdir(folder):
            return True
    return False


def already_has_edit_distance(file_path: str, reference: Reference) -> bool:
    with open(file_path, 'r') as current_file:
        program: str = current_file.read()
        return '# Edit distance to ' + str(reference) in program


def no_program(fixed_program: str) -> bool:
    return fixed_program.startswith('# Impossible')


def impossible(program_path: str) -> bool:
    fixed_program = get_file_content(program_path)
    return no_program(fixed_program)


def get_testcases(problem_path: str) -> List[Tuple[str, str]]:
    testcases_path = os.path.join(problem_path, 'testcases')
    if os.path.isdir(testcases_path):
        inputs = SortedSet([f.path for f in os.scandir(testcases_path) if f.is_file() and '_inp.txt' in f.name],
                           key=lambda x: x)
        outputs = SortedSet([f.path for f in os.scandir(testcases_path) if f.is_file() and '_out.txt' in f.name],
                            key=lambda x: x)
        return [(i, o) for i, o in zip(inputs, outputs)]
    return []


def same_fixes(fixes1: List[Fix], fixes2: List[Fix]) -> bool:
    if len(fixes1) != len(fixes2):
        return False
    if len(fixes1) > 1:
        fixes1.sort(key=cmp_to_key(lambda x, y: x.lineno < y.lineno))
        fixes2.sort(key=cmp_to_key(lambda x, y: x.lineno < y.lineno))
    for fix1, fix2 in zip(fixes1, fixes2):
        if fix1 != fix2:
            return False
    return True


def get_files(folder: str, settings: Settings, extension: str, contained=None, not_contained=None) -> List[str]:
    files = settings.get_files(folder, [extension])
    return [os.path.basename(f) for f in files if valid_file(f, contained, not_contained)]


def valid_file(file, contained: List[str], not_contained: List[str]) -> bool:
    file_content = open(file, 'r').read()
    if contained:
        for a_string in contained:
            if file_content.find(a_string) == -1:
                return False
    if not_contained:
        for a_string in not_contained:
            if file_content.find(a_string) != -1:
                return False
    return True


def count_results(folder: str, settings: Settings, extension: str, contained=None, not_contained=None) -> int:
    return len(get_files(folder, settings, extension, contained, not_contained))


def collect_overall_statistics(checkers: List[Checker]):
    summary_file_name = checkers[0].statistics_file_name(summary_file=True)
    print(summary_file_name)
    first = True
    with open(summary_file_name, 'w') as summary_file:
        for checker in checkers:
            statistics_file_name = checker.statistics_file_name()
            with open(statistics_file_name, 'r') as statistics_file:
                lines = statistics_file.readlines()
                if first:
                    summary_file.write(lines[0])  # write the header only once
                    first = False
                summary_file.write(lines[-1])
