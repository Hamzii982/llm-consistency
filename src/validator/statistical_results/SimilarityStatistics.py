from statistics import mean

from src.runner.Settings import Settings
from src.validator.statistical_results.Statistics import Statistics


class SimilarityStatistics(Statistics):

    def __init__(self, settings: Settings, problem: str, program: str = ''):
        super().__init__(settings, problem, program)
        self.tested_programs: int = 0
        self.tested_variants: int = 0
        self.edit_distance_fixed_program: int = -1
        self.edit_distances_variants = []
        self.__min_distance: int = -1
        self.__max_distance: int = -1
        self.__average_distance: float = 0

    def compute(self):
        if len(self.edit_distances_variants) > 0:
            self.__min_distance = min(self.edit_distances_variants)
            self.__max_distance = max(self.edit_distances_variants)
            self.__average_distance = mean(self.edit_distances_variants)

    def __str__(self):
        self.compute()
        as_string = self.settings_info()
        as_string += ' Tested fixed programs (original program + variants): ' + str(self.tested_programs)
        as_string += ' Tested fixed variants: ' + str(self.tested_variants)
        as_string += ' Edit distance fixed program: ' + str(self.edit_distance_fixed_program)
        as_string += ' Min edit distance (variants): ' + str(self.__min_distance)
        as_string += ' Max edit distance (variants): ' + str(self.__max_distance)
        as_string += ' Average edit distance (variants): ' + str(self.__average_distance)
        return as_string

    def csv_header(self):
        return ['LLM', 'Incremental prompting', 'Check fixes', 'Max attempts', 'Problem', 'Program',
                'Tested fixed programs (original program + variants)', 'Tested fixed variants',
                'Edit distance fixed program', 'Min edit distance (variants)', 'Max edit distance (variants)',
                'Average edit distance (variants)']

    def as_csv(self):
        self.compute()
        return [self.settings.llm_model, self.settings.incremental_prompting, self.settings.check_fixes,
                self.settings.max_attempts, self.problem, self.program, self.tested_programs, self.tested_variants,
                self.edit_distance_fixed_program, self.__min_distance, self.__max_distance, self.__average_distance]
