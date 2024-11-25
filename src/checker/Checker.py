import csv
import os

from abc import ABC, abstractmethod
from src.runner.Settings import Settings
from src.checker.statistics.ConsistencyStatistics import Statistics
from src.utils.FileUtils import delete_file
from src.utils.StatisticsUtils import summary, sorted_programs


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
                programs = [f.path for f in os.scandir(problem) if f.is_dir() and f.name != 'testcases']
                for program in sorted_programs(programs):
                    self.create_results_folders(program)
                    stats: Statistics = self.statistics_for_program(problem, program)
                    if first:
                        first = False
                        writer.writerow(stats.csv_header())
                    writer.writerow(stats.as_csv())
                    statistics_for_problem.append(stats)
                current_summary = summary(statistics_for_problem)
                summaries.append(current_summary)
                writer.writerow(current_summary.as_csv())
                writer.writerow([])
            writer.writerow(summary(summaries, overall=True).as_csv())

    def statistics_file_name(self, summary_file: bool = False) -> str:
        if not summary_file:
            return 'statistical_results' + '_' + self.type() + '_' + str(self.settings) + '.csv'
        else:
            return 'statistical_results' + '_' + self.type() + '_summary_' + self.settings.llm_model + '.csv'

    def delete_all_statistics(self):
        delete_file(os.path.join('results', self.statistics_file_name()))
        delete_file(os.path.join('results', self.statistics_file_name(summary_file=True)))

    @abstractmethod
    def statistics_for_program(self, problem_path, program_path) -> Statistics:
        pass

    # This method is not abstract, as it is not needed by the SimilarityChecker
    def create_results_folders(self, program_path: str):
        pass

    @abstractmethod
    def check_program(self, program_path: str):
        pass

    @abstractmethod
    def type(self) -> str:
        pass
