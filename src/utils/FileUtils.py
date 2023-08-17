import os
import shutil


def create_folder(path: str):
    if not os.path.exists(path):
        os.makedirs(path)


def record_result(variant: str, folder: str, initial_output: str, variant_output: str):
    shutil.copy(variant, folder)
    variant_file_name: str = os.path.basename(variant)
    with open(folder + '/' + variant_file_name, 'a') as moved_variant:
        moved_variant.write('\n\n\n' + initial_output + '\n' + variant_output)


def as_comment(result: str) -> str:
    result_as_comment = ''
    for line in result.split('\n'):
        result_as_comment += '#' + line + '\n'
    return result_as_comment
