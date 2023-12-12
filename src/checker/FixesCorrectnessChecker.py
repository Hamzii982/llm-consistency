from src.checker.CorrectnessChecker import CorrectnessChecker
from src.runner.Settings import Settings


class FixesCorrectnessChecker(CorrectnessChecker):

    def __init__(self, settings: Settings):
        super().__init__(settings)

    def type(self) -> str:
        return 'fixes_correctness'
