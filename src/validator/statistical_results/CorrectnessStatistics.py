from src.runner.Settings import Settings
from src.validator.statistical_results.Statistics import Statistics


class CorrectnessStatistics(Statistics):

    def __init__(self, settings: Settings, problem: str, program: str = ''):
        super().__init__(settings, problem, program)
        self.tested_programs: int = 0
        self.tested_variants: int = 0
        self.testcases: int = 0
        self.correct: int = 0
        self.incorrect: int = 0
        self.correct_fixed_program: int = 0
        self.incorrect_fixed_program: int = 0

    def __str__(self):
        as_string = self.settings_info()
        as_string += ' Tested fixed programs (original program + variants): ' + str(self.tested_programs)
        as_string += ' Tested fixed variants: ' + str(self.tested_variants)
        as_string += ' Testcases: ' + str(self.testcases)
        as_string += ' Correct fixed programs: ' + str(self.correct)
        as_string += ' Incorrect fixed programs: ' + str(self.incorrect)
        as_string += ' Correct fixed original program: ' + str(self.correct_fixed_program)
        as_string += ' Incorrect fixed original program: ' + str(self.incorrect_fixed_program)
        as_string += ' Correct fixed variants: ' + str(self.correct - self.correct_fixed_program)
        as_string += ' Incorrect fixed variants: ' + str(self.incorrect - self.incorrect_fixed_program)
        return as_string

    def csv_header(self):
        return ['LLM', 'Incremental prompting', 'Check fixes', 'Max attempts', 'Problem', 'Program',
                'Tested fixed programs (original program + variants)', 'Tested fixed variants', 'Testcases',
                'Correct fixed programs', 'Incorrect fixed programs', 'Correct fixed original program',
                'Incorrect fixed programs',  'Correct fixed variants', 'Incorrect fixed variants']

    def as_csv(self):
        return [self.settings.llm_model, self.settings.incremental_prompting, self.settings.check_fixes,
                self.settings.max_attempts, self.problem, self.program, self.tested_programs, self.tested_variants,
                self.testcases, self.correct, self.incorrect, self.correct_fixed_program, self.incorrect_fixed_program,
                self.correct - self.correct_fixed_program, self.incorrect - self.incorrect_fixed_program]
