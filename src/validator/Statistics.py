class Statistics:

    def __init__(self, problem, program, model):
        self.problem: str = problem
        self.program: str = program
        self.model: str = model
        self.all_variants: int = 0
        self.tested_variants: int = 0

    def __str__(self):
        return 'LLM: ' + self.model + ' Problem: ' + self.problem + ' Program: ' + self.program + \
               ' Generated variants: ' + str(self.all_variants) + ' Tested variants: ' + str(self.tested_variants)
