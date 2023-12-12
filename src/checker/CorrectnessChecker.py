import os

from src.checker.Checker import Checker
from src.runner.Settings import Settings
from src.utils.CheckerUtils import delete_results_for_settings
from src.utils.FileUtils import create_folder
from src.utils.RunnerUtils import rename_results_for_settings


class CorrectnessChecker(Checker):

    def __init__(self, settings: Settings):
        super().__init__(settings)
        self.program_to_results = {}

        for problem in [f.path for f in os.scandir('problems') if f.is_dir()]:
            for program in [f.path for f in os.scandir(problem) if f.is_dir() and f.name != 'testcases']:
                self.create_results_folders(program)

    def create_results_folders(self, program_path: str):
        correct = os.path.join(program_path, 'correct')
        incorrect = os.path.join(program_path, 'incorrect')
        create_folder(correct)
        create_folder(incorrect)
        self.program_to_results[program_path] = (correct, incorrect)

    def delete_results(self, extensions: [str]):
        delete_results_for_settings('correct', self.settings, extensions)
        delete_results_for_settings('incorrect', self.settings, extensions)

    def rename_results(self, new_settings: Settings):
        rename_results_for_settings('correct', self.settings, new_settings)
        rename_results_for_settings('incorrect', self.settings, new_settings)
