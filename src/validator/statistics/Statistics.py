from abc import ABC


class Statistics(ABC):

    def __init__(self, model: str, problem: str, program: str = ''):
        self.problem: str = problem
        self.program: str = program
        self.model: str = model

    def as_csv(self):
        pass

    def csv_header(self):
        pass
