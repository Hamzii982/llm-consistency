from abc import ABC

from src.runner.Settings import Settings


class Statistics(ABC):

    def __init__(self, settings: Settings, problem: str, program: str = ''):
        self.settings = settings
        if problem != '':
            self.problem: str = problem
        else:
            self.problem: str = 'Overall'
        self.program: str = program

    def settings_info(self) -> str:
        as_string = 'LLM: ' + self.settings.llm_model + \
                    ' Independent queries: ' + str(self.settings.independent_queries) + \
                    ' Incremental prompting: ' + str(self.settings.incremental_prompting) + \
                    ' Check fixed program: ' + str(self.settings.check_fixed_program) + \
                    ' Percentage of testcases used for validation: ' + str(self.settings.percentage_for_validation) + \
                    ' Check fixes: ' + str(self.settings.check_fixes) + \
                    ' Max attempts: ' + str(self.settings.max_attempts)
        if self.problem != 'Overall':
            as_string += ' Problem: ' + self.problem
        else:
            as_string += ' Overall: '
        if self.program != '':
            as_string += ' Program: ' + self.program
        return as_string

    def csv_header(self):
        return ['Problem', 'Program', 'Settings', 'LLM', 'Independent queries', 'Incremental prompting',
                'Check fixed program', 'Percentage of testcases for validation', 'Check fixes', 'Max attempts']

    def as_csv(self):
        return [self.problem, self.program, self.settings, self.settings.llm_model, self.settings.independent_queries,
                self.settings.incremental_prompting, self.settings.check_fixed_program,
                self.settings.percentage_for_validation, self.settings.check_fixes, self.settings.max_attempts]
