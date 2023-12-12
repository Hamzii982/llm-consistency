from src.checker.Checker import Checker
from src.runner.Settings import Settings


class CorrectnessChecker(Checker):

    def __init__(self, settings: Settings):
        super().__init__(settings)
