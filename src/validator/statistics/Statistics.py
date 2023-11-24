from abc import ABC

from src.runner.Settings import Settings


class Statistics(ABC):

    def __init__(self, settings: Settings, problem: str, program: str = ''):
        self.settings = settings
        self.problem: str = problem
        self.program: str = program

    def settings_info(self) -> str:
        as_string = 'LLM: ' + self.settings.llm_model + \
                    ' Incremental prompting: ' + self.settings.incremental_prompting + \
                    ' Check fixes: ' + self.settings.check_fixes + \
                    ' Max attempts: ' + self.settings.max_attempts + \
                    ' Problem: ' + self.problem
        if self.program != '':
            as_string += ' Program: ' + self.program
        return as_string

    def as_csv(self):
        pass

    def csv_header(self):
        pass
