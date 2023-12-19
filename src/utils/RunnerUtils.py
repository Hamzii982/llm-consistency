import re
import os
import shutil
from typing import List

from src.fixes.Fix import Fix
from src.fixes.FixesFactory import FixesFactory
from src.runner.Settings import Settings
from src.utils.FileUtils import index_start_driver_code, name_without_extension, get_result_file_content


def get_test_driver(program_path: str) -> str:
    with open(program_path, 'r') as file:
        file_content = file.read()
        index = index_start_driver_code(file_content)
        return file_content[index:]


def get_llm_fixed_program_path(program_path: str, settings: Settings, buggy_program_name: str) -> str:
    return os.path.join(program_path, 'cached', str(settings) + '_' + buggy_program_name + '_' + 'fixed.py')


def llm_fixed_program_path(program_path: str, settings: Settings) -> str:
    buggy_program_path = get_buggy_program_path(program_path)
    buggy_program_name = name_without_extension(buggy_program_path)
    return get_llm_fixed_program_path(program_path, settings, buggy_program_name)


def get_fixed_variants(program_path: str, settings: Settings) -> List:
    variants = get_variants(program_path)
    return [get_llm_fixed_program_path(program_path, settings, name_without_extension(variant)) for variant in variants]


def get_buggy_program_name(program_path: str) -> str:
    buggy_program_path = get_buggy_program_path(program_path)
    return name_without_extension(buggy_program_path)


def get_cached_program(program_path: str, settings: Settings, buggy_program_name: str) -> str | None:
    fixed_program_path = get_llm_fixed_program_path(program_path, settings, buggy_program_name)
    return get_result_file_content(fixed_program_path)


def get_cached_fixes(program_path: str, settings: Settings, buggy_program_name: str) -> List[Fix] | None:
    fixes_path = get_fixes_path(program_path, settings, buggy_program_name)
    return get_fixes(fixes_path, settings)


def get_fixes(fixes_path: str, settings: Settings) -> List[Fix] | None:
    fixes_file_content = get_result_file_content(fixes_path, fixes=True)
    if fixes_file_content is None:
        return None
    return get_list_of_fixes(fixes_file_content, settings.check_fixes)


def get_cached_results(program_path: str, settings: Settings, buggy_program_name: str) -> \
        (str | None, List[Fix] | None):
    fixed_solution_class = get_cached_program(program_path, settings, buggy_program_name)
    fixes = get_cached_fixes(program_path, settings, buggy_program_name)
    return fixed_solution_class, fixes


def get_fixes_path(program_path: str, settings: Settings, buggy_program_name: str) -> str:
    return os.path.join(program_path, 'cached', str(settings) + '_' + buggy_program_name + '_' + 'fixes.txt')


def get_list_of_fixes(fixes_str: str, check: bool) -> List[Fix]:
    fixes = []
    if len(fixes_str) == 0:
        return fixes

    factory = FixesFactory()
    for fix in fixes_str.split('\n'):
        matched = re.search(r"Line (-?\d+):(.*)", fix)
        lineno = int(matched.group(1))
        text = matched.group(2).lstrip()
        fixes.append(factory.create(lineno, text, check))

    return fixes


def get_buggy_program_path(program_path: str) -> str:
    return os.path.join(program_path, 'buggy.py')


def get_variants(program_path: str):
    variants_path = os.path.join(program_path, 'variants')
    if os.path.isdir(variants_path):
        return [f.path for f in os.scandir(variants_path) if f.is_file()]
    return []


def as_comment(result: str) -> str:
    result_as_comment = ''
    for line in result.split('\n'):
        result_as_comment += '# ' + line + '\n'
    return result_as_comment


def as_string(fixes: List[Fix]) -> str:
    return '\n'.join([str(fix) for fix in fixes])


def required_extension(file_name: str, extensions: [str]) -> bool:
    for extension in extensions:
        if file_name.endswith(extension):
            return True
    return False


def files_for_settings(folder, settings: Settings, extensions: [str]) -> List:
    return [f.path for f in os.scandir(folder) if f.is_file() and required_extension(f.name, extensions) and
            str(settings) in f.name]


def rename_results_for_settings(folder_name: str, old_settings: Settings, new_settings: Settings):
    for problem in [f.path for f in os.scandir('problems') if f.is_dir()]:
        for program in [f.path for f in os.scandir(problem) if f.is_dir() and f.name != 'testcases']:
            folder = os.path.join(program, folder_name)
            if os.path.isdir(folder):
                for file in files_for_settings(folder, old_settings, ['.py', '.txt']):
                    new_file_path = file.replace(str(old_settings), str(new_settings))
                    shutil.move(file, new_file_path)


def copy_results_for_settings(folder_name: str, old_settings: Settings, new_settings: Settings, extension: str):
    for problem in [f.path for f in os.scandir('problems') if f.is_dir()]:
        for program in [f.path for f in os.scandir(problem) if f.is_dir() and f.name != 'testcases']:
            folder = os.path.join(program, folder_name)
            if os.path.isdir(folder):
                for file in files_for_settings(folder, old_settings, [extension]):
                    new_file_path = file.replace(str(old_settings), str(new_settings))
                    shutil.copy(file, new_file_path)
