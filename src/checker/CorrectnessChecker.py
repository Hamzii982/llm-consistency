import os
from abc import ABC

from src.checker.Checker import Checker
from src.runner.Settings import Settings
from src.utils.FileUtils import create_folder


class CorrectnessChecker(Checker, ABC):

    def __init__(self, settings: Settings):
        super().__init__(settings)
        self.program_to_results = {}

    def create_results_folders(self, program_path: str):
        correct = os.path.join(program_path, 'correct')
        incorrect = os.path.join(program_path, 'incorrect')
        create_folder(correct)
        create_folder(incorrect)
        self.program_to_results[program_path] = (correct, incorrect)
