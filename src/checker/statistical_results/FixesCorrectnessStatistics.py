from src.checker.statistical_results.Statistics import Statistics
from src.runner.Settings import Settings


class FixesCorrectnessStatistics(Statistics):

    def __init__(self, settings: Settings, problem: str, program: str = ''):
        super().__init__(settings, problem, program)
        self.tested_fixes: int = 0
        self.correct: int = 0
        self.correct_no_tran: int = 0
        self.incorrect: int = 0
        self.invalid: int = 0
        self.correct_original_fixes: int = 0
        self.correct_no_trans_original_fixes: int = 0
        self.incorrect_original_fixes: int = 0
        self.invalid_original_fixes: int = 0

    def __str__(self):
        as_string = self.settings_info()
        as_string += ' Tested fixes (original program + variants): ' + str(self.tested_fixes)
        as_string += ' Correct fixes original program: ' + str(self.correct_original_fixes)
        as_string += ' Correct fixes (removed transformation) original program: ' + \
                     str(self.correct_no_trans_original_fixes)
        as_string += ' Incorrect fixes original program: ' + str(self.incorrect_original_fixes)
        as_string += ' Invalid fixes original program: ' + str(self.invalid_original_fixes)
        as_string += ' Correct fixes variants: ' + str(self.correct - self.correct_original_fixes)
        as_string += ' Correct fixes (removed transformation) variants: ' + \
                     str(self.correct_no_tran - self.correct_no_trans_original_fixes)
        as_string += ' Incorrect fixes variants: ' + str(self.incorrect - self.incorrect_original_fixes)
        as_string += ' Invalid fixes variants: ' + str(self.invalid - self.incorrect_original_fixes)
        return as_string

    def csv_header(self):
        return super().csv_header() + ['Tested fixes (original program + variants)', 'Correct fixes original program',
                                       'Correct fixes (removed transformation) original program', 'Incorrect fixes '
                                       'original program', 'Invalid fixes original program', 'Correct fixes original '
                                       'program', 'Correct fixes (removed transformation) variants', 'Incorrect fixes '
                                       'variants', 'Invalid fixes variants']

    def as_csv(self):
        return super().as_csv() + [self.tested_fixes, self.correct_original_fixes, self.correct_no_trans_original_fixes,
                                   self.incorrect_original_fixes, self.invalid_original_fixes, self.correct -
                                   self.correct_original_fixes, self.correct_no_tran -
                                   self.correct_no_trans_original_fixes, self.incorrect - self.incorrect_original_fixes,
                                   self.invalid - self.incorrect_original_fixes]

