import os
import shutil


def create_folder(path: str):
    if not os.path.exists(path):
        os.makedirs(path)


def move(variant: str, folder: str, initial_output: str, variant_output: str):
    shutil.copy(variant, folder)
    variant_file_name: str = os.path.basename(variant)
    with open(folder + '/' + variant_file_name, 'a') as moved_variant:
        moved_variant.write(initial_output + '\n' + variant_output)
