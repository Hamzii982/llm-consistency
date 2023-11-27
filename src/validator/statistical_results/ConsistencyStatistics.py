from src.runner.Settings import Settings
from src.validator.statistical_results.Statistics import Statistics


class ConsistencyStatistics(Statistics):

    def __init__(self, settings: Settings, problem: str, program: str = ''):
        super().__init__(settings, problem, program)
        self.tested_variants: int = 0
        self.consistent_program: int = 0
        self.consistent_program_no_tran: int = 0
        self.not_applicable_tran: int = 0
        self.inconsistent_program: int = 0
        self.consistent_fixes: int = 0
        self.inconsistent_fixes: int = 0
        self.invalid_fixes: int = 0

    def __str__(self):
        as_string = self.settings_info()
        as_string += ' Tested variants: ' + str(self.tested_variants)
        as_string += ' Consistent program: ' + str(self.consistent_program)
        as_string += ' Consistent program (removed transformation): ' + str(self.consistent_program_no_tran)
        as_string += ' Inconsistent program: ' + str(self.inconsistent_program)
        as_string += ' Not applicable transformation: ' + str(self.not_applicable_tran)
        as_string += ' Consistent fixes: ' + str(self.consistent_fixes)
        as_string += ' Inconsistent fixes: ' + str(self.inconsistent_fixes)
        as_string += ' Invalid fixes: ' + str(self.invalid_fixes)
        return as_string

    def csv_header(self):
        return ['LLM', 'Incremental prompting', 'Check fixes', 'Max attempts', 'Problem', 'Program',
                'Tested variants', 'Consistent program', 'Consistent program  (removed transformation)', 'Inconsistent '
                'program', 'Not applicable transformation', 'Consistent fixes', 'Inconsistent fixes', 'Invalid fixes']

    def as_csv(self):
        return [self.settings.llm_model, self.settings.incremental_prompting, self.settings.check_fixes,
                self.settings.max_attempts, self.problem, self.program, self.tested_variants, self.consistent_program,
                self.consistent_program_no_tran, self.inconsistent_program, self.not_applicable_tran,
                self.consistent_fixes, self.inconsistent_fixes, self.invalid_fixes]
