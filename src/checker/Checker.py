import csv
import os

from abc import ABC, abstractmethod
from copy import deepcopy
from typing import List

from src.checker.statistical_results.Constants import Consts
from src.runner.Settings import Settings
from src.checker.statistical_results.ConsistencyStatistics import Statistics
from src.utils.FileUtils import delete_file


class Checker(ABC):
    def __init__(self, settings: Settings):
        self.settings = settings

    def check_all(self):
        for problem in [f.path for f in os.scandir('problems') if f.is_dir()]:
            for program in [f.path for f in os.scandir(problem) if f.is_dir() and f.name != 'testcases']:
                self.create_results_folders(program)
                self.check_program(program)

    def collect_statistics(self):
        with open(self.statistics_file_name(), 'w') as csv_file:
            writer = csv.writer(csv_file)
            first = True
            summaries = []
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
                current_summary = self.summary(statistics_for_problem)
                summaries.append(current_summary)
                writer.writerow(current_summary.as_csv())
                writer.writerow([])
            writer.writerow(self.summary(summaries, overall=True).as_csv())

    def statistics_file_name(self, summary: bool = False) -> str:
        if not summary:
            return 'statistical_results' + '_' + self.type() + '_' + str(self.settings) + '.csv'
        else:
            return 'statistical_results' + '_' + self.type() + '_summary_' + self.settings.llm_model + '.csv'

    def delete_all_statistics(self):
        delete_file(self.statistics_file_name())
        delete_file(self.statistics_file_name(summary=True))

    @abstractmethod
    def statistics_for_program(self, problem_path, program_path) -> Statistics:
        pass

    @staticmethod
    def summary(statistics: List[Statistics], overall: bool = False) -> Statistics:
        summary_stats = deepcopy(statistics[0])
        summary_stats.data[Consts.PROG] = ''
        if overall:
            summary_stats.data[Consts.PROB] = Consts.OVERALL
        summary_stats.add_summary(statistics)
        return summary_stats

    # This method is not abstract, as it is not needed by the SimilarityChecker
    def create_results_folders(self, program_path: str):
        pass

    @abstractmethod
    def check_program(self, program_path: str):
        pass

    @abstractmethod
    def type(self) -> str:
        pass
