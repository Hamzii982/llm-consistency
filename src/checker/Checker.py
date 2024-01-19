import csv
import os

from abc import ABC
from src.runner.Settings import Settings
from src.checker.statistical_results.ConsistencyStatistics import Statistics


class Checker(ABC):
    def __init__(self, settings: Settings):
        self.settings = settings

    def check_all(self):
        for problem in [f.path for f in os.scandir('problems') if f.is_dir()]:
            for program in [f.path for f in os.scandir(problem) if f.is_dir() and f.name != 'testcases']:
                self.create_results_folders(program)
                self.check_program(program)

    def collect_statistics(self):
        with open('statistical_results' + '_' + self.type() + '_' + str(self.settings) + '.csv', 'w') as csv_file:
            writer = csv.writer(csv_file)
            first = True
            for problem in [f.path for f in os.scandir('problems') if f.is_dir()]:
                statistics_for_problem = []
                for program in [f.path for f in os.scandir(problem) if f.is_dir() and f.name != 'testcases']:
                    self.create_results_folders(program)
                    stats: Statistics = self.statistics_for_program(problem, program)
                    if first:
                        first = False
                        writer.writerow(stats.csv_header())
                    writer.writerow(stats.as_csv())
                    statistics_for_problem.append(stats)
                writer.writerow(self.summary(statistics_for_problem).as_csv())
                writer.writerow([])

    def statistics_for_program(self, problem_path, program_path) -> Statistics:
        pass

    def summary(self, statistics: [Statistics]) -> Statistics:
        pass

    def create_results_folders(self, program_path: str):
        pass

    def check_program(self, program_path: str):
        pass

    def type(self) -> str:
        pass

    def delete_results(self, extensions: [str]):
        pass

    def rename_results(self, new_settings: Settings):
        pass
