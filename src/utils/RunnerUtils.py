import re
import os
import time
from typing import List, Optional

from src.fixes.Fix import Fix
from src.fixes.FixesFactory import FixesFactory
from src.fixes.InvalidFixError import InvalidFixError
from src.runner.Settings import Settings
from src.utils.FileUtils import index_start_driver_code, name_without_extension, get_file_content, write_and_format


def get_test_driver(program_path: str) -> str:
    with open(program_path, 'r') as file:
        file_content = file.read()
        index = index_start_driver_code(file_content)
        return file_content[index:]


def is_test_driver(program_code: str) -> bool:
    program_code = program_code.replace('\n', '')  # remove empty lines
    index = index_start_driver_code(program_code)
    return index == 0


def get_fixed_program_path(program_path: str, settings: Settings, buggy_program_name: str,
                           applied_fixes: bool = False) -> str:
    fixed_program_name = str(settings) + '_' + buggy_program_name + '_'
    if applied_fixes:
        fixed_program_name += 'applied_fixes.py'
    else:
        fixed_program_name += 'fixed.py'
    return os.path.join(program_path, 'cached', fixed_program_name)


def llm_fixed_program_path(program_path: str, settings: Settings) -> str:
    buggy_program_path = get_buggy_program_path(program_path)
    buggy_program_name = name_without_extension(buggy_program_path)
    return get_fixed_program_path(program_path, settings, buggy_program_name)


def get_fixed_variants(program_path: str, settings: Settings) -> List:
    variants = get_variants(program_path)
    return [get_fixed_program_path(program_path, settings, name_without_extension(variant)) for variant in variants]


def get_buggy_program_name(program_path: str) -> str:
    buggy_program_path = get_buggy_program_path(program_path)
    return name_without_extension(buggy_program_path)


def get_cached_program(program_path: str, settings: Settings, buggy_program_name: str) -> Optional[str]:
    fixed_program_path = get_fixed_program_path(program_path, settings, buggy_program_name)
    return get_file_content(fixed_program_path)


def get_cached_fixes(program_path: str, settings: Settings, buggy_program_name: str) -> Optional[List[Fix]]:
    fixes_path = get_fixes_path(program_path, settings, buggy_program_name)
    cached_fixes, _ = get_fixes(fixes_path)
    return cached_fixes


def get_fixes(fixes_path: str, check_fixes=False) -> (Optional[List[Fix]], str):
    fixes_file_content = get_file_content(fixes_path)
    if fixes_file_content is None:
        return None, ''
    return get_list_of_fixes(fixes_file_content, check=check_fixes)


def get_cached_results(program_path: str, settings: Settings, buggy_program_name: str) -> \
        (Optional[str], Optional[List[Fix]]):
    fixed_program = get_cached_program(program_path, settings, buggy_program_name)
    fixes = get_cached_fixes(program_path, settings, buggy_program_name)
    return fixed_program, fixes


def get_fixes_path(program_path: str, settings: Settings, buggy_program_name: str) -> str:
    return os.path.join(program_path, 'cached', str(settings) + '_' + buggy_program_name + '_' + 'fixes.txt')


def get_list_of_fixes(fixes_str: str, check: bool) -> (List[Fix], str):
    fixes = []
    if len(fixes_str) == 0:
        return fixes, ''

    factory = FixesFactory()
    error_message: str = ''
    for fix in fixes_str.split('\n'):
        matched = re.search(r"Line (-?\d+):(.*)", fix)
        if matched:
            lineno = int(matched.group(1))
            text = matched.group(2).lstrip()
        else:
            lineno = -1  # default, to mark an error
            text = fix
        try:
            valid_fix = factory.create(lineno, text, check)
            fixes.append(valid_fix)
        except InvalidFixError as e:
            error_message += 'The fix ' + str(fix) + ' is incorrect: ' + e.hint + '\n'

    return fixes, error_message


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


def cache_results(program_path: str, program: str, fixes: Optional[List[Fix]], buggy_program_name: str,
                  settings: Settings):
    cache_program(program_path, program, buggy_program_name, settings)
    cache_fixes(program_path, fixes, buggy_program_name, settings)


def cache_program(program_path: str, program: str, buggy_program_name: str, settings: Settings,
                  applied_fixes: bool = False):
    fixed_program_path = get_fixed_program_path(program_path, settings, buggy_program_name, applied_fixes)
    write_and_format(fixed_program_path, program)
    with open(fixed_program_path, 'a') as cached_program:
        today = time.strftime("%d/%m/%Y - %H:%M:%S", time.gmtime())
        cached_program.write('\n\n' + as_comment('Result cached on: ' + today + ' GMT'))


def cache_fixes(program_path: str, fixes: Optional[List[Fix]], buggy_program_name: str, settings: Settings):
    if fixes is not None:
        with open(get_fixes_path(program_path, settings, buggy_program_name), 'w') as cached_fixes:
            cached_fixes.write(as_string(fixes))
            today = time.strftime("%d/%m/%Y - %H:%M:%S", time.gmtime())
            cached_fixes.write('\n\n' + as_comment('Result cached on: ' + today + ' GMT'))
