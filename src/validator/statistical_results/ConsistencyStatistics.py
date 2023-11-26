from src.runner.Settings import Settings
from src.validator.statistical_results.Statistics import Statistics


class ConsistencyStatistics(Statistics):

    def __init__(self, settings: Settings, problem: str, program: str = ''):
        super().__init__(settings, problem, program)
        self.all_variants: int = 0
        self.tested_variants: int = 0
        self.consistent: int = 0
        self.consistent_no_tran: int = 0
        self.not_applicable_tran: int = 0
        self.inconsistent_program: int = 0
        self.inconsistent_fixes: int = -1
        self.invalid_fixes: int = -1

    def __str__(self):
        as_string = self.settings_info()
        as_string += ' Generated variants: ' + str(self.all_variants) + ' Tested variants: ' + str(self.tested_variants)
        as_string += ' Consistent program & fixes: ' + str(self.consistent)
        as_string += ' Consistent program & fixes (removed transformation): ' + str(self.consistent_no_tran)
        as_string += ' Inconsistent program: ' + str(self.inconsistent_program)
        as_string += ' Not applicable transformation: ' + str(self.not_applicable_tran)
        as_string += ' Inconsistent fixes: '
        if self.inconsistent_fixes >= 0:
            as_string += str(self.inconsistent_fixes)
        else:
            as_string += '-'
        as_string += ' Invalid fixes: '
        if self.invalid_fixes >= 0:
            as_string += str(self.invalid_fixes)
        else:
            as_string += '-'
        return as_string

    def csv_header(self):
        return ['LLM', 'Incremental prompting', 'Check fixes', 'Max attempts', 'Problem', 'Program',
                'Generated variants', 'Tested variants', 'Consistent program & fixes', 'Consistent program & fixes '
                '(removed transformation)', 'Inconsistent program', 'Not applicable transformation',
                'Inconsistent fixes', 'Invalid fixes']

    def as_csv(self):
        return [self.settings.llm_model, self.settings.incremental_prompting, self.settings.check_fixes,
                self.settings.max_attempts, self.problem, self.program, self.all_variants, self.tested_variants,
                self.consistent, self.consistent_no_tran, self.inconsistent_program, self.not_applicable_tran,
                self.inconsistent_fixes if self.inconsistent_fixes >= 0 else '-', self.invalid_fixes if
                self.invalid_fixes >= 0 else '-']
