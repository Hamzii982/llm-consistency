class Statistics:

    def __init__(self, problem, program, model):
        self.problem: str = problem
        self.program: str = program
        self.model: str = model
        self.variants: int = 0

    def __str__(self):
        return 'Problem: ' + self.problem + ' Program: ' + self.program + ' Generated variants: ' + str(self.variants)
