import os
import shutil
from typing import List

from src.runner.Settings import Settings
from src.utils.FileUtils import delete_file, delete_folder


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


def delete_results_for_settings(folder_name: str, settings: Settings, extensions: [str]):
    for problem in [f.path for f in os.scandir('problems') if f.is_dir()]:
        for program in [f.path for f in os.scandir(problem) if f.is_dir()]:
            folder = os.path.join(program, folder_name)
            if os.path.isdir(folder):
                for file in files_for_settings(folder, settings, extensions):
                    delete_file(file)
                if len(os.listdir(folder)) == 0:
                    delete_folder(folder)
