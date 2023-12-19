import os
import re
import shutil
import time
from typing import List

from sortedcontainers import SortedSet

from src.fixes.Add import Add
from src.fixes.Keyword import Keyword
from src.fixes.Replace import Replace
from src.runner.Settings import Settings
from src.utils.FileUtils import delete_file, delete_folder
from src.fixes.Fix import Fix
from src.utils.RunnerUtils import as_comment, files_for_settings


def record_result(file: str, folder: str, expected_output: str, explanation=''):
    shutil.copy(file, folder)

    today = time.strftime("%d/%m/%Y - %H:%M:%S", time.gmtime())

    file_name = os.path.join(folder, os.path.basename(file))
    with open(file_name, 'a') as updated_file:
        updated_file.write('\n' + as_comment('Experiment performed on: ' + today + ' GMT'))
        updated_file.write('\n' + expected_output)
        if explanation != '':
            updated_file.write('\n' + as_comment('Reason: ' + explanation))


def delete_results_for_settings(folder_name: str, settings: Settings, extensions: [str]):
    for problem in [f.path for f in os.scandir('problems') if f.is_dir()]:
        for program in [f.path for f in os.scandir(problem) if f.is_dir()]:
            folder = os.path.join(program, folder_name)
            if os.path.isdir(folder):
                for file in files_for_settings(folder, settings, extensions):
                    delete_file(file)
                if len(os.listdir(folder)) == 0:
                    delete_folder(folder)


def get_fixed_program_path(program_path: str) -> str:
    return os.path.join(program_path, 'fixed.py')


def get_edit_distance(file_path: str) -> int:
    with open(file_path, 'r') as current_file:
        current_program: str = current_file.read()
        matched = re.search(r"# Edit distance: (\d+)", current_program)
        return int(matched.group(1))


def already_validated(file_path: str, folders) -> bool:
    file_name = os.path.basename(file_path)
    for folder in folders:
        if file_name in os.listdir(folder):
            return True
    return False


def get_testcases(problem_path: str) -> List:
    testcases_path = os.path.join(problem_path, 'testcases')
    if os.path.isdir(testcases_path):
        inputs = SortedSet([f.path for f in os.scandir(testcases_path) if f.is_file() and '_inp.txt' in f.name],
                           key=lambda x: x)
        outputs = SortedSet([f.path for f in os.scandir(testcases_path) if f.is_file() and '_out.txt' in f.name],
                            key=lambda x: x)
        return [(i, o) for i, o in zip(inputs, outputs)]
    return []


def same_fixes(fixes1: List[Fix], fixes2: List[Fix], check_fixes: bool) -> bool:
    if len(fixes1) != len(fixes2):
        return False
    for fix1, fix2 in zip(fixes1, fixes2):
        if fix1 != fix2 and (check_fixes and not equivalent_fixes(fix1, fix2)):
            return False
    return True


def equivalent_fixes(fix1: Fix, fix2: Fix) -> bool:
    if fix1.lineno != fix2.lineno:
        return False
    if isinstance(fix1, Add) and isinstance(fix2, Replace):
        if fix1.keyword == Keyword.BEFORE:
            update = fix1.stmt1 + ' ' + fix1.stmt2
            return update == fix2.stmt2
        if fix1.keyword == Keyword.AFTER:
            update = fix1.stmt2 + ' ' + fix1.stmt1
            return update == fix2.stmt2
    if isinstance(fix1, Replace) and isinstance(fix2, Add):
        return equivalent_fixes(fix2, fix1)
    return False


def get_files(folder: str, settings: Settings, extension: str, contained=None, not_contained=None) -> List[str]:
    files = files_for_settings(folder, settings, [extension])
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
