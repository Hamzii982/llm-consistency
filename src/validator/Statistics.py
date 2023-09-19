class Statistics:

    def __init__(self, model: str, problem: str, program: str = ''):
        self.problem: str = problem
        self.program: str = program
        self.model: str = model
        self.all_variants: int = 0
        self.tested_variants: int = 0
        self.both_consistent: int = 0
        self.inconsistent_program: int = 0
        self.inconsistent_fixes: int = 0

    def __str__(self):
        as_string = 'LLM: ' + self.model + ' Problem: ' + self.problem
        if self.program != '':
            as_string += ' Program: ' + self.program
        as_string += ' Generated variants: ' + str(self.all_variants) + ' Tested variants: ' + str(self.tested_variants)
        as_string += ' Consistent program and fixes: ' + str(self.both_consistent)
        as_string += ' Inconsistent program: ' + str(self.inconsistent_program)
        as_string += ' Inconsistent fixes: ' + str(self.inconsistent_fixes)
        return as_string
