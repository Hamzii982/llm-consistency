from abc import ABC

from src.runner.Settings import Settings


class Statistics(ABC):

    def __init__(self, settings: Settings, problem: str, program: str = ''):
        self.settings = settings
        self.problem: str = problem
        self.program: str = program

    def as_csv(self):
        pass

    def csv_header(self):
        pass
