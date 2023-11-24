import re
import os
from typing import List

from src.fixes.Fix import Fix
from src.runner.Settings import Settings
from src.utils.FileUtils import delete_file, index_driver_code, basename_without_extension
from src.utils.ValidatorUtils import get_buggy_program_path


def get_test_driver(program_path: str) -> str:
    with open(program_path, 'r') as file:
        file_content = file.read()
        index = index_driver_code(file_content)
        return file_content[index:]


def get_fixed_program_path(program_path: str, settings: Settings, buggy_program_name: str) -> str:
    return os.path.join(program_path, 'cached', str(settings) + '_' + buggy_program_name + '_' + 'fixed.py')


def delete_cached_results(settings: Settings):
    for problem in [f.path for f in os.scandir('problems') if f.is_dir()]:
        for program in [f.path for f in os.scandir(problem) if f.is_dir()]:
            buggy_program_path = get_buggy_program_path(program)
            buggy_program_name = basename_without_extension(buggy_program_path)
            delete_file(get_fixed_program_path(program, settings, buggy_program_name))
            delete_file(get_fixes_path(program, settings, buggy_program_name))


def get_fixes_path(program_path: str, settings: Settings, buggy_program_name: str) -> str:
    return os.path.join(program_path, 'cached', str(settings) + '_' + buggy_program_name + '_' + 'fixes.txt')


def get_fixes(fixes_str: str, check: bool) -> List[Fix]:
    fixes = []
    for fix in fixes_str.split('\n'):
        matched = re.search(r"Line (\d+):(.*)", fix)
        lineno = int(matched.group(1))
        text = matched.group(2).lstrip()
        fixes.append(Fix(lineno, text, check))

    return fixes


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
