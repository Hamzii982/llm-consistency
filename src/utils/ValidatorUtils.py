import os
import re
import shutil
import time
from typing import List

from sortedcontainers import SortedSet

from src.runner.Settings import Settings
from src.utils.FileUtils import delete_file, delete_folder
from src.validator.fixes.Fix import Fix


def record_result(file: str, folder: str, model: str, expected_output: str, actual_output='', explanation=''):
    shutil.copy(file, folder)

    today = time.strftime("%d/%m/%Y - %H:%M:%S", time.gmtime())

    now = time.time_ns() // 1_000_000
    file_name_old = os.path.join(folder, os.path.basename(file))
    file_name_new: str = os.path.splitext(file_name_old)[0] + '_' + model + '_' + str(now) + '.py'
    os.rename(file_name_old, file_name_new)
    with open(file_name_new, 'a') as moved_file:
        moved_file.write('\n' + as_comment('Experiment performed on: ' + today + ' GMT'))
        moved_file.write('\n' + expected_output + '\n' + actual_output)
        if explanation != '':
            moved_file.write('\n' + as_comment('Reason: ' + explanation))


def as_comment(result: str) -> str:
    result_as_comment = ''
    for line in result.split('\n'):
        result_as_comment += '# ' + line + '\n'
    return result_as_comment


def files_for_model(folder, model: str) -> List:
    return [f.path for f in os.scandir(folder) if f.is_file() and model in f.name]


def all_files_for_model(folders, model: str) -> List:
    all_files = list()
    for folder in folders:
        all_files += files_for_model(folder, model)
    return all_files


def delete_results_for_model(folder_name: str, model: str):
    for problem in [f.path for f in os.scandir('problems') if f.is_dir()]:
        for program in [f.path for f in os.scandir(problem) if f.is_dir()]:
            folder = os.path.join(program, folder_name)
            if os.path.isdir(folder):
                for file in files_for_model(folder, model):
                    delete_file(file)
                if len(os.listdir(folder)) == 0:
                    delete_folder(folder)


def delete_cached_results(settings: Settings):
    for problem in [f.path for f in os.scandir('problems') if f.is_dir()]:
        for program in [f.path for f in os.scandir(problem) if f.is_dir()]:
            delete_file(get_fixed_program_path(program, settings))
            delete_file(get_fixes_path(program, settings))


def get_edit_distance(file_path: str) -> int:
    with open(file_path, 'r') as current_file:
        current_program: str = current_file.read()
        matched = re.search(r"# Edit distance: (\d+)", current_program)
        return int(matched.group(1))


def count_results(program: str, folder_name: str, model: str, contained=None, not_contained=None) -> int:
    folder = os.path.join(program, folder_name)
    if os.path.isdir(folder):
        files = files_for_model(folder, model)
        valid_files = [f for f in files if valid_file(f, contained, not_contained)]
        return len(valid_files)
    return 0


def count_known_results(program: str, model: str) -> int:
    return count_results(program, 'consistent', model) + \
           count_results(program, 'inconsistent', model)


def count_all_results(program: str, model: str) -> int:
    return count_known_results(program, model) + count_results(program, 'unknown', model)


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


def already_validated(program_path: str, model: str) -> int:
    program_path = program_path.replace('variants/', '')
    consistent = os.path.join(os.path.dirname(program_path), 'consistent')
    inconsistent = os.path.join(os.path.dirname(program_path), 'inconsistent')
    return get_frequency(program_path, consistent, model) + get_frequency(program_path, inconsistent, model)


def get_variants(program_path: str):
    variants_path = os.path.join(program_path, 'variants')
    if os.path.isdir(variants_path):
        return [f.path for f in os.scandir(variants_path) if f.is_file()]
    return []


def get_testcases(problem_path: str) -> List:
    testcases_path = os.path.join(problem_path, 'testcases')
    if os.path.isdir(testcases_path):
        inputs = SortedSet([f.path for f in os.scandir(testcases_path) if f.is_file() and '_inp.txt' in f.name],
                           key=lambda x: x)
        outputs = SortedSet([f.path for f in os.scandir(testcases_path) if f.is_file() and '_out.txt' in f.name],
                            key=lambda x: x)
        return [(i, o) for i, o in zip(inputs, outputs)]
    return []


def already_unknown(program_path: str, model: str) -> bool:
    program_path = program_path.replace('variants/', '')
    unknown = os.path.join(os.path.dirname(program_path), 'unknown')
    return get_frequency(program_path, unknown, model) > 0


def as_string(fixes: List[Fix]) -> str:
    return '\n'.join([str(fix) for fix in fixes])


def get_fixed_program_path(program_path: str, settings: Settings) -> str:
    return os.path.join(program_path, str(settings) + '_' + 'fixed.py')


def get_buggy_program_path(program_path: str) -> str:
    return os.path.join(program_path, 'buggy.py')


def get_fixes_path(program_path: str, settings: Settings) -> str:
    return os.path.join(program_path, str(settings) + '_' + 'fixes.txt')


def get_fixes(fixes_str: str, check: bool) -> List[Fix]:
    fixes = []
    for fix in fixes_str.split('\n'):
        matched = re.search(r"Line (\d+):(.*)", fix)
        lineno = int(matched.group(1))
        text = matched.group(2).lstrip()
        fixes.append(Fix(lineno, text, check))

    return fixes


def same_fixes(fixes1: List[Fix], fixes2: List[Fix]) -> bool:
    if len(fixes1) != len(fixes2):
        return False
    for fix1, fix2 in zip(fixes1, fixes2):
        if fix1 != fix2 and not fix1.equivalent(fix2):
            return False
    return True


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


def get_result_file_content(path: str) -> str | None:
    if os.path.isfile(path):
        with open(path, 'r') as cached_result:
            file_content = cached_result.read()
            try:
                if '# Driver Code Starts' in file_content:
                    index_driver_code = file_content.index('# Driver Code Starts')
                    return file_content[:index_driver_code]
                if 'if __name__ == "__main__":' in file_content:
                    index_main = file_content.index('if __name__ == "__main__":')
                    return file_content[:index_main]
                index = file_content.index('\n\n# Result cached on:')
                return file_content[:index]
            except ValueError:
                return file_content
    return None
