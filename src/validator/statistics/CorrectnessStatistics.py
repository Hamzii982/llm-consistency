from src.runner.Settings import Settings
from src.validator.statistics.Statistics import Statistics


class CorrectnessStatistics(Statistics):

    def __init__(self, settings: Settings, problem: str, program: str = ''):
        super().__init__(settings, problem, program)
        self.tested_programs: int = 0
        self.testcases: int = 0
        self.correct: int = 0
        self.incorrect: int = 0

    def __str__(self):
        as_string = self.settings_info()
        as_string += ' Tested fixed programs: ' + str(self.tested_programs)
        as_string += ' Testcases: ' + str(self.testcases)
        as_string += ' Correct fixed programs: ' + str(self.correct)
        as_string += ' Incorrect fixed programs: ' + str(self.incorrect)
        return as_string

    def csv_header(self):
        return ['LLM', 'Incremental prompting', 'Check fixes', 'Max attempts', 'Problem', 'Program',
                'Tested fixed programs', 'Testcases', 'Correct fixed programs', 'Incorrect fixed programs']

    def as_csv(self):
        return [self.settings.llm_model, self.settings.incremental_prompting, self.settings.check_fixes,
                self.settings.max_attempts, self.problem, self.program, self.tested_programs, self.testcases,
                self.correct, self.incorrect]
