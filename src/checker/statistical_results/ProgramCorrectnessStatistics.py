from src.runner.Settings import Settings
from src.checker.statistical_results.Statistics import Statistics


class ProgramCorrectnessStatistics(Statistics):

    def __init__(self, settings: Settings, problem: str = '', program: str = ''):
        super().__init__(settings, problem, program)
        self.tested_programs: int = 0
        self.testcases: int = 0
        self.correct: int = 0
        self.incorrect: int = 0
        self.correct_fixed_program: int = 0
        self.incorrect_fixed_program: int = 0

    def __str__(self):
        as_string = self.settings_info()
        as_string += ' Testcases: ' + str(self.testcases)
        as_string += ' Tested fixed programs (original program + variants): ' + str(self.tested_programs)
        as_string += ' Correct fixed programs (original program + variants): ' + str(self.correct)
        as_string += ' Correct fixed programs [%]: ' + str(self.correct * 100 / self.tested_programs)
        as_string += ' Correct fixed original program: ' + str(self.correct_fixed_program)
        as_string += ' Incorrect fixed original program: ' + str(self.incorrect_fixed_program)
        as_string += ' Correct fixed variants: ' + str(self.correct - self.correct_fixed_program)
        as_string += ' Incorrect fixed variants: ' + str(self.incorrect - self.incorrect_fixed_program)
        return as_string

    def csv_header(self):
        return super().csv_header() + ['Testcases', 'Tested fixed programs (original program + variants)',
                                       'Correct fixed programs (original program + variants)',
                                       'Correct fixed programs [%]', 'Correct fixed original program',
                                       'Incorrect fixed original program', 'Correct fixed variants',
                                       'Incorrect fixed variants']

    def as_csv(self):
        return super().as_csv() + [self.testcases, self.tested_programs, self.correct,
                                   self.correct * 100 / self.tested_programs, self.correct_fixed_program,
                                   self.incorrect_fixed_program, self.correct - self.correct_fixed_program,
                                   self.incorrect - self.incorrect_fixed_program]
