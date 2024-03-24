import csv
import os
from typing import List, Dict

from src.checker.Checker import Checker
from src.checker.statistical_results.Constants import Consts
from src.checker.statistical_results.Statistics import Statistics
from src.runner.Settings import Settings


class Overview:

    def __init__(self, checkers: List[Checker], minimal: bool):
        self.checkers = checkers
        self.llm_model = self.checkers[0].settings.llm_model
        self.minimal = minimal

        # all the checkers should be for the same LLM model
        for checker in self.checkers:
            assert (self.llm_model == checker.settings.llm_model)

    def collect_statistics(self):
        if self.minimal:
            results_file_name = 'statistical_results_%s_min.csv' % self.llm_model
        else:
            results_file_name = 'statistical_results_%s.csv' % self.llm_model
        with open(results_file_name, 'w') as csv_file:
            writer = csv.writer(csv_file)
            first = True
            for problem in [f.path for f in os.scandir('problems') if f.is_dir()]:
                statistics_for_problem: Dict[(Settings, str), Statistics] = {}
                for program in [f.path for f in os.scandir(problem) if f.is_dir() and f.name != 'testcases']:
                    header = []
                    for checker in self.checkers:
                        checker.create_results_folders(program)
                        stats: Statistics = checker.statistics_for_program(problem, program)
                        header += stats.csv_header(minimal=self.minimal)
                        settings = stats.data[Consts.SETTINGS]
                        key = (settings, program)
                        if key in statistics_for_problem.keys():
                            statistics_for_problem[key] = statistics_for_problem[key].merge(stats)
                        else:
                            statistics_for_problem[key] = stats
                if first:
                    header = self.unique(header)  # remove duplicated elements
                    writer.writerow(header)
                    first = False
                for statistics in statistics_for_problem.values():
                    writer.writerow(statistics.as_csv(minimal=self.minimal))
                writer.writerow([])

    @staticmethod
    def unique(elements):
        seen = set()
        return [x for x in elements if not (x in seen or seen.add(x))]
