import os
import shutil


def create_folder(path):
    if not os.path.exists(path):
        os.makedirs(path)

def move_variant_to_folder(variant, folder):
    shutil.copy(variant, folder)