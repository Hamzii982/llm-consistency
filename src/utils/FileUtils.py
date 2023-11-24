import os
import shutil
import re
from typing import List

from src.fixes.Fix import Fix
from src.runner.Settings import Settings


def create_folder(path: str):
    if not os.path.exists(path):
        os.makedirs(path)


def delete_folder(folder_path):
    if os.path.exists(folder_path) and os.path.isdir(folder_path):
        shutil.rmtree(folder_path)


def delete_file(file_path):
    if os.path.exists(file_path) and os.path.isfile(file_path):
        os.remove(file_path)


def write_and_format(program_path: str, program: str):
    with open(program_path, 'w') as cached_program:
        cached_program.write(program)
    os.system('black -q ' + program_path)  # format the cached file


def get_result_file_content(path: str) -> str | None:
    if os.path.isfile(path):
        with open(path, 'r') as cached_result:
            file_content = cached_result.read()
            index = index_driver_code(file_content)
            if index != -1:
                return file_content[:index]
            index = file_content.find('\n\n# Result cached on:')
            if index != -1:
                return file_content[:index]
            return file_content
    return None


def index_driver_code(file_content: str) -> int:
    index = file_content.find('# Driver Code Starts')
    if index != -1:
        return index
    return file_content.find('if __name__ == "__main__":')


def get_test_driver(program_path: str) -> str:
    with open(program_path, 'r') as file:
        file_content = file.read()
        index = index_driver_code(file_content)
        return file_content[index:]


def get_fixed_program_path(program_path: str, settings: Settings) -> str:
    return os.path.join(program_path, 'cached', str(settings) + '_' + 'fixed.py')


def delete_cached_results(settings: Settings):
    for problem in [f.path for f in os.scandir('problems') if f.is_dir()]:
        for program in [f.path for f in os.scandir(problem) if f.is_dir()]:
            delete_file(get_fixed_program_path(program, settings))
            delete_file(get_fixes_path(program, settings))


def get_fixes_path(program_path: str, settings: Settings) -> str:
    return os.path.join(program_path, 'cached', str(settings) + '_' + 'fixes.txt')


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
