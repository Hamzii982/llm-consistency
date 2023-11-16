from src.validator.statistics.Statistics import Statistics


class ConsistencyStatistics(Statistics):

    def __init__(self, model: str, problem: str, program: str = ''):
        super().__init__(model, problem, program)
        self.tested_programs: int = 0
        self.correct: int = 0
        self.incorrect: int = 0