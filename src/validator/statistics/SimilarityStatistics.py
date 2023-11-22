from statistics import mean

from src.validator.statistics.Statistics import Statistics


class SimilarityStatistics(Statistics):

    def __init__(self, model: str, problem: str, program: str = ''):
        super().__init__(model, problem, program)
        self.tested_programs: int = 0
        self.edit_distances = []
        self.min_distance: int = -1
        self.max_distance: int = -1
        self.average_distance: float = 0

    def compute(self):
        self.min_distance = min(self.edit_distances)
        self.max_distance = max(self.edit_distances)
        self.average_distance = mean(self.edit_distances)

    def __str__(self):
        self.compute()
        as_string = 'LLM: ' + self.model + ' Problem: ' + self.problem
        if self.program != '':
            as_string += ' Program: ' + self.program
        as_string += ' Tested fixed programs: ' + str(self.tested_programs)
        as_string += ' Min edit distance: ' + str(self.min_distance)
        as_string += ' Max edit distance: ' + str(self.max_distance)
        as_string += ' Average edit distance: ' + str(self.average_distance)
        return as_string

    def csv_header(self):
        return ['LLM', 'Problem', 'Program', 'Tested fixed programs', 'Min edit distance', 'Max edit distance',
                'Average edit distance']

    def as_csv(self):
        self.compute()
        return [self.model, self.problem, self.program, self.tested_programs, self.min_distance, self.max_distance,
                self.average_distance]