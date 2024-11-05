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
        correct = os.path.join(program_path, 'correct', self.reference_folder())
        incorrect = os.path.join(program_path, 'incorrect', self.reference_folder())
        no_program = os.path.join(program_path, 'no_program', self.reference_folder())
        create_folder(correct)
        create_folder(incorrect)
        create_folder(no_program)
        self.program_to_results[program_path] = (correct, incorrect, no_program)

    def reference_folder(self) -> str:
        return ''
