import os
import shutil
from typing import List, Optional

from src.utils.DriverCode import DriverCode


def create_folder(path: str):
    if not os.path.exists(path):
        os.makedirs(path)


def delete_folder(folder_path):
    if os.path.exists(folder_path) and os.path.isdir(folder_path):
        shutil.rmtree(folder_path)


def delete_file(file_path):
    if os.path.exists(file_path) and os.path.isfile(file_path):
        os.remove(file_path)


def is_empty(folder_path):
    return len(os.listdir(folder_path)) == 0


def write_and_format(program_path: str, program: str):
    with open(program_path, 'w') as cached_program:
        cached_program.write(program)
    os.system('black -q ' + program_path)  # format the cached file


def name_without_extension(file_path: str) -> str:
    return os.path.splitext(os.path.basename(file_path))[0]


def get_extension(file_path: str) -> str:
    return os.path.splitext(os.path.basename(file_path))[1]


def get_file_content(path: str, remove_final_comments: bool = False, remove_test_driver=False) -> Optional[str]:
    if os.path.isfile(path):
        with open(path, 'r') as cached_result:
            file_content = cached_result.read()
            index = file_content.find('\n\n# Result cached on:')
            if index != -1:
                file_content = file_content[:index]
            if path.endswith('.py') and remove_final_comments:
                file_content_without_comments = ''
                lines = file_content.split('\n')
                for line in lines:
                    if remove_test_driver and line.startswith(str(DriverCode.START)):
                        break
                    file_content_without_comments += line + '\n'
                    if line.startswith(str(DriverCode.END)):
                        break  # do not include anything after the driver code (e.g., info about the mutation)
                return file_content_without_comments
            return file_content
    return None


def index_start_driver_code(file_content: str) -> int:
    index = file_content.find(str(DriverCode.START))
    if index != -1:
        return index
    index = file_content.find('if __name__ == "__main__":')
    if index != -1:
        return index
    return file_content.find('if __name__ == \'__main__\':')


def format_fixes(gpt_fixes: str) -> List[str]:
    gpt_fixes_lines = gpt_fixes.split('\n')
    fixes = []
    for fix in gpt_fixes_lines:
        fix = fix.strip()
        if len(fix) == 0:
            continue  # skip empty lines
        if fix.startswith('because'):  # the model wrote the explanation in a separate line
            fixes[-1] += ' ' + fix
        else:
            fixes.append(fix)
    return fixes
