from src.runner.Settings import Settings
from src.checker.statistical_results.Statistics import Statistics


class ConsistencyStatistics(Statistics):

    def __init__(self, settings: Settings, problem: str = '', program: str = ''):
        super().__init__(settings, problem, program)
        self.tested_variants: int = 0
        self.consistent_program_with_tran: int = 0
        self.consistent_program_no_tran: int = 0
        self.not_applicable_tran: int = 0
        self.inconsistent_program: int = 0
        self.consistent_fixes: int = 0
        self.inconsistent_fixes: int = 0
        self.invalid_fixes: int = 0

    def __str__(self):
        consistent = self.consistent_program_with_tran + self.consistent_program_no_tran
        as_string = self.settings_info()
        as_string += ' Tested variants: ' + str(self.tested_variants)
        as_string += ' Consistent program (with/without transformation): ' + str(consistent)
        as_string += ' Consistent program [%]: ' + str(consistent * 100 / self.tested_variants)
        as_string += ' Consistent program (with transformation): ' + str(self.consistent_program_with_tran)
        as_string += ' Consistent program (removed transformation): ' + str(self.consistent_program_no_tran)
        as_string += ' Inconsistent program: ' + str(self.inconsistent_program)
        as_string += ' Not applicable transformation: ' + str(self.not_applicable_tran)
        as_string += ' Consistent fixes: ' + str(self.consistent_fixes)
        as_string += ' Consistent fixes [%]: ' + str(self.consistent_fixes * 100 / self.tested_variants)
        as_string += ' Inconsistent fixes: ' + str(self.inconsistent_fixes)
        as_string += ' Invalid fixes: ' + str(self.invalid_fixes)
        return as_string

    def csv_header(self):
        return super().csv_header() + ['Tested variants', 'Consistent program (with/without transformation)',
                                       'Consistent program [%]', 'Consistent program (with transformation)',
                                       'Consistent program  (removed transformation)', 'Inconsistent program',
                                       'Not applicable transformation', 'Consistent fixes', 'Consistent fixes [%]',
                                       'Inconsistent fixes', 'Invalid fixes']

    def as_csv(self):
        consistent = self.consistent_program_with_tran + self.consistent_program_no_tran
        return super().as_csv() + [self.tested_variants, consistent, consistent * 100 / self.tested_variants,
                                   self.consistent_program_with_tran, self.consistent_program_no_tran,
                                   self.inconsistent_program, self.not_applicable_tran, self.consistent_fixes,
                                   self.consistent_fixes * 100 / self.tested_variants, self.inconsistent_fixes,
                                   self.invalid_fixes]
