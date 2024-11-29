import csv
import os
from typing import List, Dict

from src.checker.Checker import Checker
from src.checker.Reference import Reference
from src.checker.statistics.Constants import Consts
from src.checker.statistics.Statistics import Statistics
from src.runner.Settings import Settings
from src.utils import StatisticsUtils
from src.utils.FileUtils import delete_file
from src.utils.StatisticsUtils import summary, merge, sorted_programs


class Overview:

    def __init__(self, checkers: List[Checker], minimal: bool):
        self.checkers = checkers
        self.llm_model = self.checkers[0].settings.llm_model
        self.minimal = minimal
        self.ref = self.checkers[0].settings.fixes_reference

        # all the checkers should be for the same LLM model
        for checker in self.checkers:
            assert (self.llm_model == checker.settings.llm_model)

        # all the checkers should have the same fixes references
        for checker in self.checkers:
            assert (self.ref == checker.settings.fixes_reference)

    def get_results_file_name(self):
        if self.minimal:
            return os.path.join('results', 'statistical_results_%s_%s_min.csv' % (self.ref, self.llm_model))
        return os.path.join('results', 'statistical_results_%s_%s.csv' % (self.ref, self.llm_model))

    def collect_statistics(self):
        results_file_name = self.get_results_file_name()
        with open(results_file_name, 'w') as csv_file:
            writer = csv.writer(csv_file)
            first = True
            settings_to_summaries: Dict[Settings, List[Statistics]] = {}
            for problem in [f.path for f in os.scandir('problems') if f.is_dir()]:
                statistics_for_problem: Dict[(Settings, str), Statistics] = {}
                settings_to_stats: Dict[Settings, List[Statistics]] = {}
                programs = [f.path for f in os.scandir(problem) if f.is_dir() and f.name != 'testcases']
                for program in sorted_programs(programs):
                    header = []
                    for checker in self.checkers:
                        checker.create_results_folders(program)
                        stats: Statistics = checker.statistics_for_program(problem, program)
                        header += stats.csv_header(minimal=self.minimal)
                        settings = stats.data[Consts.SETTINGS]
                        key = (settings, program)
                        if key in statistics_for_problem.keys():
                            statistics_for_problem[key] = merge(statistics_for_problem[key], stats)
                        else:
                            statistics_for_problem[key] = stats
                if first:
                    header = StatisticsUtils.unique(header)  # remove duplicated elements
                    writer.writerow(header)
                    first = False
                for statistics in statistics_for_problem.values():
                    writer.writerow(statistics.as_csv(minimal=self.minimal))
                    settings = statistics.data[Consts.SETTINGS]
                    if settings in settings_to_stats.keys():
                        settings_to_stats[settings].append(statistics)
                    else:
                        settings_to_stats[settings] = [statistics]
                for statistics in settings_to_stats.values():
                    current_summary = summary(statistics)
                    settings = statistics[0].data[Consts.SETTINGS]
                    if settings in settings_to_summaries.keys():
                        settings_to_summaries[settings].append(current_summary)
                    else:
                        settings_to_summaries[settings] = [current_summary]
                    writer.writerow(current_summary.as_csv(minimal=self.minimal))
                writer.writerow([])
            for summaries in settings_to_summaries.values():
                writer.writerow(summary(summaries, overall=True).as_csv(minimal=self.minimal))

    def delete_statistics(self):
        results_file_name = self.get_results_file_name()
        delete_file(results_file_name)
